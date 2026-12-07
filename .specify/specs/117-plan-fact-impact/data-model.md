# Data Model — Plan Fact Impact Sweep & Expected Artifact Set

**Feature**: 117 | **Date**: 2026-11-30 | **Spec**: `.specify/specs/117-plan-fact-impact/requirements.md`

All entities below are **document-embedded records**: they live inside markdown artifacts the workflow produces (plan.md, tasks.md, a feature detail), and their shapes are what the contract tests read. There is no runtime store, schema file or registry (FR-011; A-01). Section names are cited as `[[STR-NNN]]` per the requirements citation convention.

## E-1 — Fact Impact Sweep Record

Carrier: the plan's `[[STR-001]]` section, exactly one per plan.

| Field | Type | Rule |
|-------|------|------|
| `facts` | list of E-2 | one entry per fact class the feature changes; at least the three classes V-1 names |
| `scope` | repo-relative path or subtree + the executed filter (globs/extensions) | the test-tree range actually searched; the recorded scope MUST equal the coverage of the recorded command — a command filtered to `*.py`/`*.md`/`*.sh` is recorded under that filter, never under a wider unfiltered scope |
| `reading` | `hits` or `no hits` | `no hits` is written literally when every fact executed to zero hits; an empty section is a defect |

Invariants:
- **I-1** Every E-2 entry carries its own pattern, scope, executed command and complete hit result; an unexecuted or non-reproducible search is not a sweep entry (FR-002).
- **I-2** Re-running every recorded command against the recorded scope yields the same hit set (FR-002; SC-001).
- **I-3** Zero-hit facts remain listed with their pattern, command and an explicit zero-hit reading; absence of an entry never reads as "no impact" (FR-002).

## E-2 — Sweep Fact Entry

| Field | Type | Rule |
|-------|------|------|
| `fact` | text | the fact the feature changes, in one line |
| `class` | `token` \| `count` \| `wording` \| other named class | V-1: the first three are mandatory when the feature changes such a fact |
| `pattern` | text | the exact search pattern; quoted so it can be re-run |
| `scope` | path + executed filter | test-tree range for this fact, same path-plus-filter rule as E-1 |
| `command` | text | the exact command executed, repo-root-relative |
| `hits` | list of E-3 | the complete result; `none` only with the explicit zero-hit reading |

## E-3 — Hit Entry

| Field | Type | Rule |
|-------|------|------|
| `locator` | repo-relative path, plus node id when the runner can select it | V-2 |
| `pinned_text` | text | the currently asserted literal, count or phrase |
| `classification` | `affected` \| `coincidental` | closed; every hit carries exactly one (FR-003) |
| `reason` | text | required for `coincidental`: why no assertion changes |

## E-4 — Affected Pinned Test Entry (specialization of E-3)

Adds one field to E-3 with `classification: affected`:

| Field | Type | Rule |
|-------|------|------|
| `expected_repin` | text | the post-change pinned text (the line the test will assert after the change) |

Invariants:
- **I-4** An `affected` entry without `expected_repin`, or with an empty locator, is not a valid affected entry; tasks cannot claim it (FR-003, FR-004).
- **I-5** A fact pinned in both a source and its mirror is listed once per location, and each `affected` entry's re-pin covers its own side (mirror obligation; edge case in requirements § Edge Cases).
- **I-6** No hit may be dropped: the hit count per fact equals the number of E-3 entries for that fact (FR-003).

## E-5 — Expected Artifact Set Declaration

Carrier: plan § Project Structure, H3 `[[STR-002]]`, exactly one per plan; settled before the plan checkpoint (FR-005).

| Field | Type | Rule |
|-------|------|------|
| `form` | `standard` \| `reduced` | V-3 |
| `members` | list of E-6 | every artifact the feature creates or modifies, whole-file paths (V-4) |
| `omissions` | list of (standard member, reason) | required from each omitted standard member when `form: reduced`; forbidden as an empty placeholder when `form: standard` |
| `lifecycle_target` | E-7 | named member with registration rule, or the explicit `none` reading |

Invariants:
- **I-7** Every member is a whole-file path with a category from V-3's closed set and a create-or-modify value; directory-level membership is not a member (SC-005 counts whole files).
- **I-8** Every sweep-hit pinned test file recorded as `affected` appears as a `pinned-test` member; a `coincidental` hit never becomes a member (FR-005).
- **I-9** The declaration is the input the review-side derivation rule reads; the rule stays owned by `shared/workflow/acceptance-hardening.md` § Review Composition, and no second enumeration or validator exists (FR-006).
- **I-13** The membership fingerprint is sha256 over the UTF-8 bytes of the sorted member paths — one repo-relative path per line, each line terminated by one LF, no other bytes; `notes/pre-change-measurements.md` records the digest beside the sorted member list, so the frozen set is reviewable without re-hashing.

## E-6 — Expected Artifact Member

| Field | Type | Rule |
|-------|------|------|
| `path` | repo-relative path | whole file; V-4 |
| `category` | `standard-spec-stage` \| `feature-delivery` \| `pinned-test` \| `lifecycle-target` | closed set per FR-005 |
| `action` | `create` \| `modify` | closed |

## E-7 — Standard Lifecycle Target

| Field | Type | Rule |
|-------|------|------|
| `declaration` | text | the repository-declared surface every feature must create or update, with its registration rule owner |
| `reading` | `present` \| `none` | `none` is written explicitly, never by silence (FR-007) |

This repository's reading is `present`: the `.specify/features.md` registry row plus the bound feature detail file, registration rule owner `shared/workflow/feature-integration.md` § Feature Binding Rules. For repositories without such a declaration the plan writes the explicit `none` reading; the template keeps both branches (SC-004).

## E-8 — Planned Delivery Projection

Carrier: feature detail `[[STR-004]]`, exactly one per detail.

| Line | Content | Rule |
|------|---------|------|
| `expected_set` | pointer to plan § `[[STR-002]]` plus the declaration form (`standard` / `reduced`) | pointer shape only |
| `sweep` | pointer to plan § `[[STR-001]]` plus the result (`affected: <n>` or `no hits`) | `no hits` written literally when applicable |

Invariant:
- **I-10** The section carries no member list, hit list, assertion text or count beyond the two pointer lines; a mechanical grep over the section for those values returns zero (FR-009; SC-006).

## E-9 — Plan-Derived Coverage Map

Carrier: tasks `[[STR-003]]`, exactly one per tasks document.

| Field | Type | Rule |
|-------|------|------|
| `source` | `affected-pinned-test` \| `expected-artifact` | closed |
| `entry` | locator (E-4 locator or E-6 path) | must equal a plan-side entry verbatim |
| `owning_task` | task id(s) | at least one; the row's description produces, updates, or executes the re-pin |

Invariant:
- **I-11** Every E-4 entry and every E-6 member has at least one owning row; an unclaimed entry blocks the tasks document from being judged complete (FR-004, FR-008).
- **I-12** The map never introduces a source entry absent from the plan's two sections (no orphan rows).

## E-10 — Fixture Matrix (evidence carrier, test data)

Lives under `tests/fixtures/plan-fact-impact/`; not part of the product surface.

| Fixture | Shape | Proves |
|---------|-------|--------|
| `seeded/` | one planted token, one planted count, one planted wording, each pinned by at least one fixture test | SC-001 (complete hits, re-pin pairs, reproducible commands); SC-002 rehearsal source |
| `plans/standard-set.plan.md` | E-5 with `form: standard` | accepted by the judgment helper |
| `plans/reduced-set.plan.md` | E-5 with `form: reduced` and per-member reasons | accepted; its tasks side is `tasks/reduced-set.tasks.md` |
| `plans/missing-declaration.plan.md` | no `[[STR-002]]` section | judgment helper goes red (anti-vacuity leg) |
| `tasks/standard-set.tasks.md` | E-9 covering all members and affected entries | accepted |
| `tasks/unclaimed-member.tasks.md` | one member unclaimed | completeness judgment red |
| `tasks/reduced-set.tasks.md` | E-9 paired with `plans/reduced-set.plan.md`; no row for the omitted member | tasks side of the reduced-set acceptance leg (C-213) |
| `feature-details/with-hits.feature-detail.md` | E-8 with `affected: n` | projection accepted; zero-copy grep passes |
| `feature-details/no-hits.feature-detail.md` | E-8 with `no hits` | explicit zero-hit projection |
| `lifecycle/registry-fixture.md` + `lifecycle/plan-with-target.md` | closure-registry-shaped declaration, one row per file | target named as standard member with registration rule; its tasks side is `lifecycle/tasks-with-registration.tasks.md` |
| `lifecycle/tasks-with-registration.tasks.md` | E-9 carrying the target's registration row | tasks side of the lifecycle acceptance leg (C-214) |
| `lifecycle/plan-no-target.md` | no lifecycle declaration | explicit `none` reading |

## E-11 — Expected-Artifact-Set Expansion Waiver

The only lawful escape from the membership frozen at the pre-change baseline (SC-005; contracts C-409, GATE-9, T029). One record per expansion; no other form counts as a waiver.

| Field | Type | Rule |
|-------|------|------|
| `member` | repo-relative whole-file path | the member added after the baseline freeze; carries an E-6 category |
| `baseline` | commit SHA + ISO date | the frozen baseline the expansion postdates |
| `reason` | text | why the member was not discoverable when the declaration was finalized |
| `authority` | user ruling | a user-authored record or the user's own session ruling; a driver's or an agent's confirmation, and the absence of objection, are never waivers (the same boundary the feature detail's `Implemented → Ready for Review` gate applies to its waiver) |

Invariants:
- **I-14** A waiver record is one dated file under this spec's `test-evidence/` (or `notes/`) — itself inside the SC-005 spec-directory allowance — and the expanded member is written into the plan `[[STR-002]]` table in the same change, with a note naming its waiver file.
- **I-15** The containment check reads a membership difference as compliant only when a waiver record covering the added member exists and the plan table carries it; with neither, the difference voids SC-005.

## Validation rules (closed)

- **V-1** Mandatory fact classes: `token` (token/literal strings), `count` (counts/numbers), `wording` (wording/phrases). The plan author may add same-kind classes, each with its own pattern and command (FR-001).
- **V-2** A hit locator is a repo-relative path; a test-node id is appended when the runner can select it. Absolute paths and bare file names are invalid.
- **V-3** `form` is `standard` or `reduced`; a reduced form requires one reason per omitted standard member (FR-005).
- **V-4** Member paths are whole files, repo-relative, and unique within the declaration.

## State transitions

Not applicable: every entity is an artifact of one stage; nothing mutates after the stage checkpoint except by the plan-revision edge case, where a revised plan re-runs the sweep and updates the tasks map, and the old mapping must not survive as valid coverage (requirements § Edge Cases).