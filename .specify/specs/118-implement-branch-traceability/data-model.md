# Data Model — Implement Declared-Branch Traceability（实现声明分支追溯）

**Schema owner**: this file is the single owner of the record shapes below. The checker
(`scripts/python/declared-branch-check.py`) implements them; `plan.md` and `contracts/` reference
them by `DM-NNN` id and do not restate field lists elsewhere.

## Identifiers

- `DM-\d{3}` — a **data-model branch identifier** (this plan fixes the grammar required by A-03).
  A definition is either a line whose first non-space content, after an optional heading/list prefix,
  is the bold token `**DM-NNN**`, or a Markdown table row whose first cell is `DM-NNN`. Anchor
  resolution for every feature’s `data-model.md` uses exactly this grammar; features that declare no
  `DM-` ids expose no data-model anchors (they still expose FR and clause anchors).
- `DB-` + 12 lowercase hex — a candidate id computed by the checker (see DM-002, invariant I-4).

## Entities

| ID | Entity | Fields (semantics) | Owner surface |
|----|--------|--------------------|---------------|
| DM-001 | Entry baseline row | `baseline_commit` (git SHA at implement entry), `baseline_tree_clean` (`clean` \| `dirty`), captured before the first task | `verification.md` § Baseline |
| DM-002 | Branch candidate | `candidate_id`, `path` (repo-relative), `line` (current-tree 1-based), `snippet` (trimmed added line, ≤200 chars), `surface_class` (`code` \| `text`; derived from the `path` extension: `.py`/`.sh` → `code`, `.md` → `text`; other extensions never become candidates and land in `skipped_files[]`), `pattern_family` (closed set: `code-conditional` \| `code-loop-exit` \| `code-exception` \| `shell-case` \| `text-conditional` — the single `BRANCH_PATTERNS` table maps every pattern to exactly one of these) | checker `collect` output; echoed in DM-004 |
| DM-003 | Classification ledger | file-level: `schema="declared-branch-classifications/1"`, `entries[]`; per entry: `candidate_id`, `classification` (`new` \| `moved` \| `excluded`), `reason` (the classification reason — one sentence, non-empty), `justification` (the FR-002 anchor–branch justification — one sentence, non-empty and REQUIRED on `new` rows; not required on `moved`/`excluded` rows), `anchors` (list of anchor tokens; the key MUST be present for `new` — an empty list is legal and yields untraceable, never an input error) | `test-evidence/declared-branch-classifications.json` (run-authored) |
| DM-004 | Declared-branch inventory | `schema="declared-branches/1"`, `feature`, `baseline_commit`, `generated_at`, `counts{declared,traced,untraceable}`, `new_rows[]` (DM-002 fields + `reason` + `justification` + `anchors[]{token,kind,resolved}`), `moved_rows[]` (DM-002 fields + `reason`), `excluded_rows[]` (DM-002 fields + `reason`), `untraceable[]` (DM-002 fields + `reason` + `unresolved_anchors[]`), `skipped_files[]` (each entry `{path, skip_reason}` with `skip_reason` ∈ `deleted` \| `binary` \| `undeclared-extension`) | `test-evidence/declared-branches.json` (checker-written, whole-file regeneration) |
| DM-005 | Traceability anchor | `token` (raw string), `kind` (`fr` \| `clause` \| `data-model` \| `unresolvable`), `resolved` (bool) | inventory rows; resolution sources below |
| DM-006 | Declared-branch reading | `declared_branch_counts` (`declared=N traced=N untraceable=N` \| `not-evaluated (<named cause>)` — any `derive` exit-2 cause, e.g. first-capture failure, ledger error, parameter/baseline error; never zero), `declared_branch_untraceable` (`none` \| `; `-separated `<id>@<path>:<line> (<reason>[, anchors: <token>…])` entries — the `anchors:` part is present iff the row has cited-but-unresolvable anchors), `declared_branch_inventory` (repo-relative path \| `none`) | `verification.md` § Declared-branch traceability reading |

**Anchor resolution sources** (all in the target feature directory, existence-based):

| Kind | Token grammar | Definition source |
|------|---------------|-------------------|
| `fr` | `FR-\d{3}` | `requirements.md` line `- **FR-NNN**: …` |
| `clause` | `C-\d+(\.\d+)?` | any `contracts/*.md` clause definition per `shared/definitions/contract-clause-definitions.md` — all six owner forms (canonical Markdown plus legacy/YAML) are recognized read-only for resolution; new authoring stays canonical |
| `data-model` | `DM-\d{3}` | `data-model.md` definition per this file’s § Identifiers |

## Invariants

- **I-1**: DM-001 is captured before the first task; a missing capture or `dirty` tree is a named
  first-capture failure for DM-006 — it MUST NOT be read as zero branches (A-04).
- **I-2**: Every DM-002 candidate has exactly one DM-003 entry; a missing, duplicated or unknown
  `candidate_id` is an input error (checker exit 2) naming the candidate — candidates are never
  silently dropped.
- **I-3**: Over `new` rows only, `declared = traced + untraceable`; `moved` and `excluded` rows are
  listed separately and never enter the three counts.
- **I-4**: `candidate_id = "DB-" + sha256("<path>\n<snippet>\n<occurrence-index>")[:12]`, where the
  occurrence index is the 1-based count of identical `(path, snippet)` pairs in enumeration order;
  ids are stable while the content is unchanged.
- **I-5**: A `new` row is `traced` iff at least one cited anchor resolves; otherwise it is
  `untraceable` and every cited-but-unresolvable anchor is named beside it.
- **I-6**: DM-004 is regenerated wholesale by every `derive`; two derives on the same tree produce an
  identical comparable projection (all fields except `generated_at`) — SC-003.
- **I-7**: DM-006’s counts equal DM-004’s `counts` and its untraceable list names each DM-004
  `untraceable` row together with the row’s cited-but-unresolvable anchors (when any); a reader
  judges the reading without opening the inventory.
- **I-8**: Mirror-side copies are not separate candidates: when a paired canonical source also changed
  (`MIRROR_PAIRS` from `scripts/python/sync-mirrors.py`), the mirror path is excluded and the source
  counts once (US2-AC3).
- **I-9**: Zero new branches is a present reading: `declared=0 traced=0 untraceable=0`, never an
  absent slot.
- **I-10**: No entity introduces a new store root: DM-003/DM-004 live under the existing
  `test-evidence/`; DM-001/DM-006 live in the existing `verification.md`.