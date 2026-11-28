# Data Model — Surface Interface Classification（表面接口分类）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**Stage**: plan (Phase 1) · **Date**: 2026-11-28
**Owners read by this model**: the new owner page `shared/definitions/surface-interface-definitions.md` (principle, vocabulary, response and programmatic contracts); `shared/definitions/script-interface-definitions.md` (marker key and grammar); `shared/declarations/facts/concurrency-class.yaml` (only where a surface's own execution class matters, not for the surface classification).

This model is a design projection. Every meaning it names is owned by the owner page or the named sibling document; this file must not become a second definition point.

## 1. Entity inventory

| ID | Entity | Role |
|----|--------|------|
| E-1 | Surface | One command or skill — the classified unit |
| E-2 | Classification | The closed binary facing value |
| E-3 | Surface Marker | The declared key/value pair on a surface file |
| E-4 | Surface Inventory | The derived single view of all surfaces |
| E-5 | Classification Finding | One named defect from the checker |
| E-6 | Human-Facing Response Contract | The rule set for a human entry's default behavior |
| E-7 | Default Response Declaration | A surface's three-field declaration of that behavior |
| E-8 | Programmatic Contract | The machine contract of an internal surface |
| E-9 | Human Entry Pointer | The declared human path for an internal surface |
| E-10 | Rollout Batch | One surface-family change unit with its evidence |
| E-11 | Session Summary Report | The humanize no-arg report instance |

## 2. Entities and fields

### E-1 Surface

| Field | Type | Meaning |
|-------|------|---------|
| `unit_id` | string | `/speckit.<stem>` for a command, `skill:<dir-name>` for a skill |
| `kind` | `command` \| `skill` | The surface kind |
| `path` | repo-relative path | The authoritative source file |
| `layer` | `commands` \| `skills-external` \| `skills-internal` \| `client-command-copy` | The tree that carries the declaration |
| `classification` | E-2 | The declared facing value |
| `declaration_block` | string \| null | `## Default Response` for external, `## Programmatic Contract` for internal |
| `human_entry` | E-9 \| null | Required for internal skills, null otherwise |

A surface is identified by `unit_id`; the path is its authoritative declaration site in the current tree mode. A surface carries exactly one classification (I-1).

### E-2 Classification

Closed two-value domain:

| Value | Synonym in prose | Meaning |
|-------|------------------|---------|
| `external` | `human-facing` | A human expresses intent in natural language at a chat entry; the default response is a human-readable answer |
| `internal` | `machine-facing` | A machine (command, skill, script, agent) calls it through a programmatic contract; it is not a human entry |

The equivalence `external` = `human-facing` and `internal` = `machine-facing` is declared **once** on the owner page. No third value, no `unclassified` member: an absent or invalid declaration is a finding, not a classification.

### E-3 Surface Marker

| Field | Type | Meaning |
|-------|------|---------|
| `key` | literal `classification` | The marker key (owned with its grammar by `script-interface-definitions.md`) |
| `value` | E-2 | The declared value |
| `occurrences` | integer | Exactly 1 in the file's frontmatter; 0 and 2 are findings |
| `site` | `skill-frontmatter` \| `command-frontmatter` \| `generated-copy-marker-line` | Where the marker is read |

Skills declare it in `SKILL.md` YAML frontmatter. Command templates declare it in the template frontmatter. Per-tool command copies carry the value in the generated AUTO-GENERATED marker line; client-install mode reads it there.

### E-4 Surface Inventory

| Field | Type | Meaning |
|-------|------|---------|
| `mode` | `framework-source` \| `client-install` | Which authoritative tree was enumerated |
| `roots` | list of paths | The roots read in that mode |
| `surfaces` | list of E-1 | Every enumerated surface, one row each |
| `coverage` | object | Counts by kind, layer and classification; gap count |
| `generated_at` | ISO-8601 timestamp | The run time of this view |

The inventory is derived per run. It is not written to a file by the checker unless the caller redirects standard output; no repository file holds a second per-surface table (I-8).

### E-5 Classification Finding

| Field | Type | Meaning |
|-------|------|---------|
| `kind` | closed domain (below) | The defect class |
| `surface` | `unit_id` \| path | The named subject |
| `detail` | string | What was observed |
| `line` | integer \| null | Line in the surface file where applicable |

Closed `kind` domain:

| Kind | Trigger |
|------|---------|
| `missing-classification` | A surface has no marker, or a client command copy has no classification token |
| `duplicate-classification` | A surface file carries the key twice, or client copies of one stem disagree |
| `invalid-classification` | The value is outside `external` / `internal` |
| `layer-conflict` | A skill's value contradicts its layer (`skills/external` ↔ external; `skills/internal` ↔ internal) |
| `command-entry-conflict` | A command template declares `internal` |
| `dangling-classification` | A marker appears inside the declaration roots but outside the enumerated surface set (scope excludes `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and ignored paths) |
| `inventory-truncated` | A required root is missing, empty, or yields zero surfaces |
| `copy-disagreement` | Client-install mode finds the same command stem with different values across tool trees |

### E-6 Human-Facing Response Contract

| Field | Type | Meaning |
|-------|------|---------|
| `triggers` | closed domain | `no-args` \| `unclear-input` \| `unattended-missing-input` |
| `response_kinds` | closed domain | `session-or-status-summary` \| `one-clarifying-question` \| `honest-stop` |
| `grounding` | rule | Observable facts only; each fact carries an anchor (session turn, path, command, reading) |
| `empty_rule` | rule | No reportable fact ⇒ say so explicitly; no empty template and no fabricated success |
| `anti_pattern` | rule | A bare usage/flag matrix MUST NOT be the default human output; program syntax may remain for machine calls and advanced users |
| `unattended_rule` | rule | Never block, never self-answer; report the missing input or confirmation and stop |

### E-7 Default Response Declaration

| Field | Type | Meaning |
|-------|------|---------|
| `section` | literal `## Default Response` | The declaration block heading |
| `no_args` | non-empty text | What the surface does or asks when called with no arguments |
| `unclear_input` | non-empty text | The one concrete clarifying question or the status it returns |
| `unattended` | non-empty text | What it reports and that it stops |
| `standard_ref` | path \| null | A pointer to the owner page's standard declaration when the surface does not override it |

### E-8 Programmatic Contract

| Field | Type | Meaning |
|-------|------|---------|
| `section` | literal `## Programmatic Contract` | The declaration block heading |
| `invocation` | text | Explicit path / carrier form |
| `inputs` | text | Input contract or a pointer to the skill's `## Input Contract` |
| `outputs` | text | Outputs / artifacts / schema |
| `failure` | text | Fail-closed semantics; exit codes where the surface is executable |
| `human_entry` | E-9 | Always explicit |

### E-9 Human Entry Pointer

| Field | Type | Meaning |
|-------|------|---------|
| `value` | `/speckit.<stem>` \| `none` | The declared human path |
| `resolved` | boolean | Whether the named command template exists |
| `source` | path | The surface file carrying the declaration |

`none` is a legal value with honest wording (“no human entry exists for this machine surface”); a named value that does not resolve is a defect at declaration time, not a runtime surprise.

### E-10 Rollout Batch

| Field | Type | Meaning |
|-------|------|---------|
| `batch_id` | `B0`…`B4` | Foundation plus the four surface families |
| `family` | `foundation` \| `commands` \| `skills-external` \| `skills-internal` \| `templates-docs` | The batch family |
| `inventory` | E-4 projection restricted to the family | Runtime inventory taken before the change |
| `change_list` | list of paths | Every file the batch edits |
| `regression_evidence` | list of evidence pointers | Machine-contract diff, mirror/copy drift, test names |
| `substitutions` | list of records | Intentional substitutions under FR-012 |
| `state` | `inventoried` \| `changed` \| `evidenced` \| `verified` (closed) | Batch lifecycle |

### E-11 Session Summary Report

| Field | Type | Meaning |
|-------|------|---------|
| `mode` | literal `session-summary` | The humanize branch |
| `sections` | the five fixed report sections | Conclusion / Key Changes / Evidence / Risks & Limits / Next Steps |
| `facts` | list of anchored items | Each item points at a session turn, a file read/written, or a command run in this session |
| `empty_state` | boolean | True when the session has no reportable facts; the Conclusion says so |
| `dispatches` | integer | Always 0 for this mode |
| `writes` | integer | 0 unless an explicit `--output` is supplied by a future contract; the no-arg branch writes nothing |

## 3. State domains

1. **Classification** — `external` \| `internal` (E-2).
2. **Finding kind** — the eight values in E-5.
3. **Response trigger** — `no-args` \| `unclear-input` \| `unattended-missing-input` (E-6).
4. **Response kind** — `session-or-status-summary` \| `one-clarifying-question` \| `honest-stop` (E-6).
5. **Invocation channel** — `human-chat` \| `programmatic` (declared by the calling carrier when a surface can be reached from both; never inferred).
6. **Batch state** — `inventoried` \| `changed` \| `evidenced` \| `verified` (E-10).

Tree mode (`framework-source` \| `client-install`) is a field domain of E-4, not a seventh state domain.

## 4. Relationships

- E-4 contains many E-1; each E-1 owns exactly one E-3 and one E-2.
- E-1 external ⇒ exactly one E-7; E-1 internal ⇒ exactly one E-8 with one E-9.
- E-5 is produced by the checker from E-4/E-3 and names E-1 or a path.
- E-10 groups E-1 by family; a verified batch has no E-5 left in its family and carries its evidence.
- E-11 is an instance of E-6's response kinds for the humanize surface; it consumes the report shape owned by `humanize-conclusion/references/report-shape.md`.

## 5. Operations as state transitions

| Operation | Input | Output | Writes |
|-----------|-------|--------|--------|
| `surface-interface-check.py --action check` | tree | findings + coverage | nothing |
| `surface-interface-check.py --action inventory` | tree | E-4 view | nothing |
| `surface-interface-check.py --action lookup --unit-id` | unit id | one E-1 record (with E-9 for internal skills) | nothing |
| Declare/change a marker | edited surface file | new E-3 | the surface file only |
| Declare a response or contract block | edited surface file | new E-7 / E-8 | the surface file only |
| Run a rollout batch | family | E-10 row | the batch's change list only |
| Humanize no-arg | current session | E-11 | nothing |

## 6. Invariants

| ID | Invariant |
|----|-----------|
| I-1 | Every surface has exactly one classification marker; zero and two are findings. |
| I-2 | Every marker value is exactly `external` or `internal`. |
| I-3 | Every command is `external`; an `internal` command is `command-entry-conflict`. |
| I-4 | A skill's value equals its layer's convention (external tree ↔ external, internal tree ↔ internal). |
| I-5 | Classification is never inferred from executor type, model, prompt wording, author or self-description. |
| I-6 | Exactly one authoritative tree is enumerated per installation; mirrors and per-tool copies in framework-source mode are neither enumerated nor counted. |
| I-7 | Client-install mode deduplicates commands by stem and requires every present copy to agree. |
| I-8 | The inventory is derived per run; no repository file holds a second per-surface classification table. |
| I-9 | Missing, duplicate, invalid, layer-conflicting, command-conflicting, dangling and truncated states are findings; no silent default classification exists. |
| I-10 | A marker inside the declaration roots but outside the enumerated surface set is a `dangling-classification` finding; the scope excludes `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and ignored paths, so fixture and dated-record examples are not surface declarations. |
| I-11 | Renaming or merging a surface carries its marker with the file; there is no separate ledger to leave dangling. |
| I-12 | The checker is read-only, answers `-h`/`--help`/`--version` before acting, and rejects undeclared options non-zero. |
| I-13 | Every external surface declares the three default-response fields, directly or by a standard pointer. |
| I-14 | Human responses cite only observable facts with anchors; an empty fact set is stated explicitly; nothing is fabricated. |
| I-15 | A bare usage/flag matrix is never the default human output of an external surface. |
| I-16 | An unattended human-facing surface never blocks on a user answer and never answers on the user's behalf. |
| I-17 | Every default-response rule is explicit and reproducible; natural language is the expression layer only. |
| I-18 | Every internal surface declares the programmatic contract fields; a standard pointer may cover the first four, `human_entry` is explicit. |
| I-19 | `human_entry` is `/speckit.<stem>` resolving to an existing command template, or the literal `none`. |
| I-20 | An internal surface is never registered as a human entry point; a registration conflict fails. |
| I-21 | Human addressing of an internal surface fails closed, names the human entry (or `none`), and performs no half action. |
| I-22 | The humanize session summary dispatches 0 executors, acquires 0 concurrency slots and writes 0 files. |
| I-23 | Every fact in a session summary is anchored in the current session; an empty session produces an explicit no-content statement. |
| I-24 | The marker key and grammar are owned by `script-interface-definitions.md`; the values' meaning is owned by the new owner page; neither restates the other. |
| I-25 | The §1.5 third-party test reads the distribution layer only and never the facing marker. |
| I-26 | A batch is `verified` only when its family has zero open findings, its declarations are present, its docs presentations agree, its substitutions are recorded and its zero-regression evidence is attached. |

## 7. The inventory record layout (checker view)

`--action inventory --format json` emits one object with `mode`, `roots`, `generated_at`, `coverage` and `surfaces[]`; each surface row carries `unit_id`, `kind`, `path`, `layer`, `classification` (or the literal `unclassified` in the view when the marker is missing) and `human_entry` (internal skills only). `--action check --format json` emits the same identity block plus `findings[]` and `red_kind`. The text face renders the same fields; no field exists only in one face.