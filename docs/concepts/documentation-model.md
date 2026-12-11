# Documentation Model (What & Why)

> Formal home of the documentation-space design distilled from the retired notes `docs/notes/docs-design.md` and `docs/notes/notes-design.md` (spec 033, Feature 037, ADR-0001). Operated by the `/speckit.docs` reconcile command — see [../reference/commands/docs.md](../reference/commands/docs.md).

**Readers**: Project developers and their agents who write, review or navigate the `docs/` space, and the maintainers of the documentation-space rules recorded on this page.
**Reading scenario**: When deciding what a `docs/` document may carry, how to point at the owner of a concrete fact instead of copying it, or how readers and agents reach and index a document.

## Two-layer model

- **Root = thin layer (entry + index)**: never more than one screen. When a root file grows, its content sinks into `docs/` and the root keeps a summary + links.
- **`docs/` = thick layer (full content)**, split by document type, each answering one reader question:

| Directory | Question answered | Writing style |
|-----------|-------------------|---------------|
| `concepts/` | What is it? Why does it exist? | explanatory, narrative |
| `tutorials/` | How do I get started? | hand-holding, linear, clear endpoint |
| `tasks/` | How do I accomplish X? | step-wise, skimmable |
| `reference/` | What are the exact specs? | structured, complete, no narrative |
| `decisions/` | Why X over Y? | argumentative ADRs, append-only |
| `contribute/` | How do I work on this project? | procedural |
| `notes/` | (temporary holding) | no stability guarantee, lifecycle-bound |

## Reserved Filenames — uppercase special names (filename IS semantics)

`README.md` → indexes all of `docs/`; `ARCHITECTURE.md` → one-page summary of concepts + decisions; `CONTRIBUTING.md` → summary of contribute; `CHANGELOG.md` → self-contained timeline. ALL-CAPS names are **strictly reserved identifiers** (like reserved keywords): each registry entry carries fixed semantics AND a registered location (currently project root) and may appear only there. User documents must not use a reserved name; same-semantics documents elsewhere take lowercase alternatives — directory indexes are `index.md`, never a nested `README.md`. Ordinary docs are lowercase kebab-case. The registry is extensible — a new reserved name registers semantics + location. (Constitution Principle X, v1.7.0; ADR-0002.)

## Document lifecycle

```
idea/research → decisions/ (Proposed)
      ↓ Accepted
concepts/ or reference/ reflect the design
      ↓ users need operating guidance
tasks/ or tutorials/
      ↓ project evolves
decisions/ annotated Deprecated / Superseded
```

Formal directories are **append/archive-only** (stable knowledge, exits to `docs/archive/`); `notes/` is **flow-through** (in and out); root files are **one-screen signposts**.

## Notes lifecycle (exit mechanism)

Every note carries frontmatter (`title / created / expires — default created + 60 days / status: draft|expired|archived / target / tags`). State machine:

```
draft --merge into target--> archived (annotated with destination)
draft --past expires-------> expired --confirmed delete--> removed (notes zone only)
expired --renew------------> draft (new expires)
```

Deterministic automation: `python3 skills/external/create-docs/scripts/docs-utils.py --action scan|expire|clean|archive-check|stats|validate|audit` (contract: `.specify/specs/033-docs-command/contracts/docs-utils-cli.md`). Three safeguards — frontmatter metadata, engine automation, and the `/speckit.docs` reconcile loop — keep `notes/` from becoming a landfill.

## Diagram Obligation for Readers

Diagrams arrive with the documents. A formal document here carries the diagram of the structure it describes,
so a reader who opens one should expect a picture beside the prose rather than somewhere else to go looking.

Four things make a diagram findable. Its **editable source** and its **rendered face(s)** sit together in
`docs/assets/`, under one slug. The document points at a face with an ordinary relative link — that link is
the way in. And the run that produced the pair leaves a **traceability record** in `docs/.speckit/`, naming
which engine drew it and which document it belongs to.

A document with nothing to draw is not left blank: it carries a recorded **exemption** saying so, and the
exemption stays visible in every reading — it is never a silent omission.

A document that has drifted from its diagram is **reported**, by name, rather than quietly repaired. So is a
diagram that no longer has its pair. The rules behind both live with the flows that enforce them; this page
only tells you what you will meet.

## Consistency maintenance

- **Incremental**: every complex `/speckit.*` command ends with the docs-sync evaluation step (`shared/workflow/docs-step.md`): 需记录（目标文档 + 要点） or 无需记录.
- **Convergent**: `/speckit.docs` reconciles the whole space on demand (tolerance band, dry-run plan, tiered confirmation, archive-not-delete, audit trail in `docs/.speckit/`).

## R1 Content Discipline

This section defines what a `docs/` document may carry. A document carries **abstract design patterns** — the problem, the shape of an approach, applicability, tradeoffs, boundaries and when not to use it — plus concepts and navigation: the "why and how" layer. A concrete fact that code or a machine artifact records authoritatively (an enumeration list, a count, a threshold, a field or configuration literal, a version number, a file manifest, an instance of schema detail) MUST NOT be copied into a document when it already has an owner; it MUST be referenced by path or anchor. The judgment applies only to **value-claiming units** — a text unit that asserts or reproduces one of those concrete-fact classes. The unit granularity is: table → cell (mixed tables are judged cell by cell), list → list item, all other prose → paragraph. Pattern discussion that does not claim such values (problem, approach, applicability, tradeoff, boundary, when-not, concept, navigation) is outside the judgment scope and is allowed as non-concrete-fact text.

| State | Condition | Disposition |
|-------|-----------|-------------|
| S1 — Concrete fact (owner found) | Owner question = found and Drift question = yes | Pointer reference only (see the Source pointer grammar below); a derived projection shown for readability MUST carry a [[STR-001]] `Source:` pointer line. Drift question = no (the unit does not reproduce the owner's current value) → non-concrete fact (allowed). |
| S2 — Unowned concrete fact (owner absent) | Owner question = not found | MUST NOT enter the documentation space — first establish an owner in code or a machine artifact, then reference it by pointer. |
| S3 — Undecidable (owner undecidable) | Owner question = undecidable | MUST NOT enter the documentation space (conservative, same as S2); re-judge after the owner is adjudicated. |

1. **Owner question**
   Does this value have exactly one identifiable owner when the OSOT owner-selection order is applied (by pointer to the guideline)? The answer is three-valued: **found**, **not found**, or **undecidable** (two or more tied candidates that the order cannot settle, or insufficient information). A dated record is not an owner — a fact copied from a record is judged against its real owner.
2. **Drift question**
   Evaluated only when the Owner question answers **found**: if the owner's content changes while this document stays unchanged, would this text become stale?

An unowned concrete fact MUST NOT enter the documentation space.

**Allowed reference forms** are paths, identifiers, command names, link sentences that point at the owner, and derived projections that carry a [[STR-001]] `Source:` pointer line. **Forbidden copy forms** are drifting lists, values, counts or enumeration bodies that carry no resolvable pointer.

This section practices what it states: it does not re-list another owner's enumerations or values. Reserved filenames are owned by the constitution's Principle X (pointer only); the directory taxonomy, the notes lifecycle and the root-entry registry are owned by the create-docs Desired-State Baseline (pointer only).

### Source Pointer Grammar ([[STR-001]])

A derived projection that must be shown for readability carries its ownership as a pointer line, not as prose. The pointer line has a closed grammar and is judged line by line:

- **Form**: its own line (an optional `>` quote prefix is allowed), beginning case-sensitively with the literal `Source:`, followed by a single space and then **exactly one** backtick-wrapped repository-root-relative path token (an optional `#<anchor>` fragment may follow). Free notes after that token may carry backtick-wrapped identifiers or command names, but a second path-shaped token is a violation — multiple owners use multiple `Source:` lines.
- **Target**: the path MUST resolve, from the repository root, to an existing **file**; a directory path is a violation. When an anchor is given it SHOULD point at a stable heading — anchor completeness is a review dimension, not a mechanically guaranteed property.
- **Completeness**: every owner of a derived projection MUST be named by at least one `Source:` line; a missing owner line is a violation.
- **Placement**: for a table, the pointer line sits immediately before or after the table (no blank line in between); for a paragraph or an enumeration, it sits at the end of the same paragraph. A table column is not a permitted form.
- **Parse duty**: a `Source:` path that does not resolve is a pointer defect judged by the R1 mechanical guard; broken markdown links remain the reconcile's `broken-link` duty — both belong to the same pointer-defect class and share one repair path. Projection freshness (whether a shown value has drifted since its owner changed) is not mechanically guaranteed here; review and reconcile carry it.

Grammar examples and counterexamples MUST sit inside fenced code blocks: a same-shape line inside a fence never participates in line-level judgment, while an unfenced `Source:` line is a checked pointer line.

```text
Source: `docs/concepts/documentation-model.md#r1-content-discipline`
```

```text
Source: `docs/concepts/documentation-model.md` `scripts/python/doc-consistency-check.py`  # two path-shaped tokens — invalid; one line per owner
Source: `docs/concepts/`                                                                  # directory target — invalid
Source: `docs/concepts/not-a-file.md`                                                     # unresolvable path — invalid
```

R1's boundary is a closed set of four rules; no member may be added or removed:

- **B1 — Owner documents**: `shared/definitions/` and other owner documents are the authority points themselves, not copies of one; owner-document paths are excluded from R1's subject set.
- **B2 — Dated records**: evidence, verification, review and history records (the per-feature `test-evidence/` stores, `.specify/history/`, `.specify/session/`, `.specify/feedback/`) are OSOT legal repeats and are exempt. When a record is cited as current authority, the fact it carries is judged against its real owner — the record itself is not an owner; the dated ADRs under `docs/decisions/` follow the same rule when cited as current.
- **B3 — Test literal pins**: fixed expected values under `tests/` are OSOT legal repeats and are exempt.
- **B4 — Subject set**: R1 governs exactly the `docs/` document space and the outputs of `/speckit.docs` and the create-docs / improve-docs skills; non-document-space paths (`shared/`, `.specify/`, `tests/` and similar) are not in the subject set.

## R2 Navigation and Index Discipline

Every formal document in the `docs/` space carries its reader declaration at the top: two non-empty lines, `**Readers**:` and `**Reading scenario**:`, inside the existing reader face's non-empty line window. The window constant is owned by that engine and reached by pointer (`scripts/python/doc-consistency-check.py`, reader face); this page restates no value from it. The second marker carries the Purpose — what the document is for and when a reader opens it. There is no third declaration form and no "equivalent extension" channel: a document either carries both markers with non-empty values, or the reader face judges it `reader-declaration-missing`. The duty applies to the root reserved entries as well; their existing gaps are part of the frozen baseline and are not repaired by this page. Formal documents are those of the `docs/` taxonomy and the root reserved entries — both enumerations are owned by the create-docs Desired-State Baseline and cited here by pointer. Temporary notes follow their existing frontmatter and lifecycle instead; that lifecycle is likewise owned by the create-docs Desired-State Baseline (by pointer, not restated).

A formal document MUST be reachable through the index chain, and reachability has exactly one judgment: the **transitive closure over file-level links out of the index nodes**. The source set is the root entry `README.md` together with every `index.md`; the reachable set is that source set plus every repository file reachable from an index node through a relative markdown link to an existing file — directory links, pure anchors and external URLs produce no edge. A document is an **orphan** when it belongs to the formal document set and is not in the reachable set; an A↔B link cycle with no start on any index node stays an orphan. The root entry and the index nodes are source-set members: they are always reachable themselves and carry no reachability duty of their own. Root-entry coverage of all of `docs/` is a **layered-navigation coverage duty**, satisfied through the area index chain, never a per-file direct-link duty (the role fact itself is owned by the create-docs Desired-State Baseline, cited by pointer). No orphan document is allowed: a new document MUST be attached to the index in the same change that introduces it, and this repository creates no `docs/index.md`.

### Link discipline

A cross-document reference MUST be a relative link whose target resolves from the referring file, and an anchor in such a link MUST point at a stable heading of the target document. Anchor completeness is a review dimension, not a mechanically guaranteed property: the mechanical minimum is path resolution, and anchor fragments are stripped before that check. A broken reference MUST be detected by the reconcile of `/speckit.docs`; the mechanical floor is the existing `broken-link` finding of `docs-utils.py --action validate`. Repair reuses the existing `fix-links` action and its collateral repair — an inbound link is repaired mechanically from the move mapping that broke it — and this discipline introduces no second repair mechanism.

The docs root index layer is the single machine-readable index.
The Documentation Map is not a second full index: it remains an environment-level table of key-document pointers, and its refresh belongs to its existing generation flow — `/speckit.docs` dispatches that refresh and never edits the compatibility instruction aliases directly.
