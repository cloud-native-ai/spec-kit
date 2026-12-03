# Research — 120-pinning-methodology（Phase 0）

**Date**: 2026-12-02 | **Stage base**: `5c553c575` | **Flow class**: `execution`（source=declaration）
**Input**: `.specify/specs/120-pinning-methodology/requirements.md`（21 FR / 8 SC / 4 STR；A-01…A-10；clarify 五项裁决）

This file resolves the plan-stage unknowns and records the measurements they rest on. Measurements M-01…M-09 were executed during this stage and saved verbatim in `test-evidence/plan-measurements.txt`; findings F-01…F-09 come from two read-only codebase exploration passes over the distribution surfaces and the test layer. No requirement premise was falsified; every evidence anchor the spec cites resolved.

## 1. Questions and decisions

### R-01 — Layer model: compose four mechanism families into one closed token set（FR-003 / A-03）

**Decision**: the owner page declares a closed **pin-layer token set（钉住层令牌）** of **7 tokens in 4 families**, each family carrying a path-only pointer to its mechanism owner. The name is qualified because prompt adherence already owns a different layer-token value domain（owner `shared/declarations/facts/prompt-adherence-layers.yaml`；成员值域不复述）; the qualification and the fifth disambiguation are defined once in `owner-page.contract.md` C-09（boundary side: `boundaries.contract.md` C-28）:

| Family | Tokens | Mechanism owner (referenced, never restated) |
|---|---|---|
| skill disclosure ladder | `skill-l0` (frontmatter description), `skill-l1` (`SKILL.md` body), `skill-l2` (`references/`), `skill-l3` (`scripts/`) | `skills/external/improve-skills/references/skill-slimming-principles.md`（L0–L3 阶梯）；预算与形状门 `skills/external/improve-skills/scripts/skill-shape.py` |
| project instructions ambient | `instructions-ambient` | `shared/workflow/symlink-model.md` + `skills/internal/manage-instructions/` |
| concept owner page | `owner-page` | `shared/definitions/` + `shared/guidelines/` + `shared/patterns/`（the definitions / guidelines / patterns documents themselves；树路径可解析） |
| command template body | `command-template` | `templates/commands/` + `scripts/python/regen-command-copies.py` |

**Rationale**: the requirement forbids inventing a ladder (A-03) and each family already has a mechanism owner that this page must not restate. A closed token set makes the layer face guard-assertable while leaving every mechanism rule at its existing owner.

**Alternatives rejected**: (a) a new standalone pinning ladder with its own budget/priority rules — would create a second mechanism owner for layers that already have one (XIV violation, IX over-engineering); (b) one token per physical file — collapses the concept into a path enumeration and drifts from the mechanism owners.

### R-02 — Pin forms: four admissible forms, content-copy excluded; priority by form order（FR-004 / FR-005）

**Decision**: closed set of **4 forms**: `pointer`（path (+ `§` anchor); carries no normativity）、`contract-line`（one concrete normative sentence + owner path; the acting reader still must open the owner）、`executable-pin`（a deterministic check implementing the owner's criterion, the criterion pinned by a test literal — legitimate duplicate #2）、`regenerated-copy`（mirror / per-tool copy; never hand-edited; drift-checked）。**Content-form restatement (owner tables, thresholds, enumerations) is not admissible.**

Precedence: the owner statement outranks every pin; among pins the form order the owner page MUST declare decides（FR-005；`layer-model.contract.md` C-15）(`contract-line` > `executable-pin` > `regenerated-copy`; `pointer` carries no normativity and never wins); a disagreement converts the losing layer into a pointer (XIV repair direction).

**Rationale**: the four forms are exactly those the requirement enumerates; the priority rule is the requirement's own FR-005 wording「钉之间按 owner 页声明的形态次序判定」. Fixing tokens now makes the closed-set guard possible.

### R-03 — Emphasis = problem-time restatement, never content duplication（FR-006 / A-02）

**Decision**: "强调" is defined as restating the rule's **concrete contract sentence at its decision point** (problem-time), with an owner pointer; repeated pinning is legal only in pointer / contract-line form over a single owner statement. The evidentiary basis is referenced by path (`skills/external/improve-skills/references/constraint-placement.md` § Evidence basis) and its numeric table is never copied. This reading matches the recorded measurements (position dominance; generalized reminders no-op; block duplication can lower adherence) and is recorded as decision tension **T-001** in `plan.md` because it overrides the user's initial "copy it in several places" premise.

### R-04 — Pattern set packaged as one sibling-named file（FR-013 / FR-017 / XVIII）

**Decision**: `shared/patterns/pinning-pattern.md` — one file，五个模式各一节（A–E）。Naming imitates the closest siblings (`reconcile-pattern.md`, `interview-pattern.md`, …: `<topic>-pattern.md`, singular), and one file yields exactly one framework-map row ("模式集各一行", FR-017). Each pattern section carries: applicability criteria, non-applicability criteria, one real in-repo example (resolvable path + `§` anchor), and an owner pointer.

**Verified example anchors**（A-09）:

| Pattern | Real example (all resolve today) |
|---|---|
| A — L1 contract line + L2 anchor + L3 script | `skills/external/improve-skills/SKILL.md` `## Hard Constraints`(L122) + `skills/external/improve-skills/references/skill-slimming-principles.md` + `skills/external/improve-skills/scripts/skill-shape.py` |
| B — cross-layer pointer-form repetition, single source | `shared/guidelines/one-source-of-truth.md` → `templates/instructions-template.md` `## One Source Of Truth`(L59) → `tests/contract/test_one_source_of_truth.py` |
| C — problem-time pointer | `shared/definitions/re-anchoring-definitions.md` → `templates/instructions-template.md` `## Re-Anchoring (不忘初心 · 温故而知新)`(L112) → `tests/contract/test_reanchoring_contract.py` |
| D — contract-inline vs descendable-content decision | `skills/external/improve-skills/references/pushdown-optimization.md` `## The ladder — one question per content chunk`(L24) / `## Pass 1 — L1 → L2 (the push)`(L48) |
| E — anti-patterns and repairs | `skills/external/improve-skills/references/constraint-placement.md` `## Fix ladder (apply in order, minimally)`(L32) + this feature's own four-surface dogfooding (SC-008) |

### R-05 — Ambient section placement and the guard literals it moves（FR-014）

**Decision**: one `## Pinning (钉住)` section, inserted **immediately after `## One Source Of Truth`**(template L59–67) — pinning is the direct extension of reference-not-copy discipline. Shape: one summary paragraph + path pointers to STR-001/STR-002/STR-003; no closed-set restatement. The live `.specify/instructions.md` gains the section through the existing additive whole-section reconcile of `scripts/bash/generate-instructions.sh` (never hand-authored), and the section-count guard literals move **41→42 (template) / 42→43 (live)** in `tests/contract/test_fast_fail_discipline.py:781-782` in the same change (guard copy, not a second source).

**Measurements**: template 41 / live 42 sections today; the only heading delta is live-only `## Recurring Operational Lessons`（M-04）. Budget `INSTRUCTIONS_BUDGET_BYTES=43008` in `generate-instructions.sh:131`; template is 36,821 B, so a ~700 B section stays well under.

### R-06 — Wiring points on existing surfaces（FR-015 / FR-016 / F-01）

**Decision**: one pointer line each:
- `skills/external/create-skills/SKILL.md` — one bullet under `## Design Principles` (no `## Hard Constraints` exists there; 178 lines / 20,212 B).
- `skills/external/improve-skills/references/constraint-placement.md` — one trailing pointer sentence in `## Fix ladder` (48 lines).
- `templates/commands/skills.md` — one entry pointer bullet in the `## Delegation` area (95 lines).
- `templates/commands/instructions.md` — one bullet in `## Skill Delegation` (80 lines).
Per-tool command copies are regenerated by `scripts/python/regen-command-copies.py`; baseline `--check` exit 0（M-06）.

### R-07 — 109 cross-reference: containment unit and placement（FR-009）

**Decision**: exactly **one added line** in the framework source `shared/definitions/prompt-adherence-definitions.md`, placed as the last line of its `## Entry(入口)` section (the discovery surface), reading as one path pointer to `shared/definitions/pinning-definitions.md`. Baseline = the file frozen at the implementation-entry commit (`test-evidence/prompt-adherence-baseline.txt`: copy or SHA-256). The guard asserts: current content minus exactly that one line is byte-identical to the baseline, and the added line's path resolves. Installation copy `.specify/shared/...` derives from the existing mirror projection and is never hand-edited.

### R-08 — Container audit: comparand, baseline and comparison unit（FR-018 / SC-006）

**Decision**: freeze at implementation entry, under `test-evidence/container-baseline/`, the frozen lists declared in `guards.contract.md` C-41（one file each）, covering FR-019's member set:
- `inventory.txt` — `surface-interface-check.py --action inventory` output **excluding the volatile `generated_at:` line**（every other line, member rows and the `coverage:` line included）. Today: `surfaces=94 commands=33 skills=61 external=51 internal=43`.
- `scanners.txt` — sorted repo-relative paths of scanner-like scripts: `scripts/python/*check*.py`, `scripts/python/*scan*.py`, `skills/external/*/scripts/*check*.py`, `skills/internal/*/scripts/*check*.py`（the two skill families sit one level deeper than `skills/*/scripts/`; the earlier glob was structurally empty — corrected here）.
- `network.txt` — sorted repo-relative paths under the `scripts/`, `skills/` and `src/` trees importing `httpx` / `requests` / `socket` / `urllib.request`（`urllib.parse` 等纯解析导入不计）. Measured 2026-12-03: 7 network-face `.py` files — 1 under `scripts/`, 5 under `skills/`, 1 under `src/`（the pre-repair `scripts/`-only scope would have missed 6 of 7）. A network import added to an existing file enters the re-derived list; a new carrier file is additionally caught by `executables.txt`.
- `stores.txt` — store names declared by `shared/declarations/facts/runtime-store-layout.yaml`.
- `executables.txt` — the sorted `*.py` / `*.sh` path set under `scripts/`, `skills/` and `src/`（`__pycache__` excluded）— the mechanical criterion for collector / scoring surface / scheduler (each necessarily has an executable carrier).
- `runtime-dirs.txt` — the store-root projections plus the non-comment rule lines of `.specify/.gitignore`.
- `gate-hits.txt` — the existing gate scanner's **per-finding output** at implementation entry（`python3 scripts/python/scan-confirmation-gates.py --json`；comparison unit = its finding lines）, covering FR-018's "既有门禁扫描的逐条 finding 输出相对基线零新增".

Allowed delta = empty set on every list. The guard re-runs each derivation and compares; inverse sample plants one invented member row and asserts red.

### R-09 — Definition-vs-mention measurement unit (A-10 / SC-002)

**Decision**: the owner page declares the counting unit mechanically: the anchored key cells of its three closed-set tables — layer tokens, pin forms, anti-pattern ids (`AP-01`…`AP-05`) — plus the bilingual concept line `Pinning（钉住）`. The unit is bounded to the owner page's own declared table mode（`owner-page.contract.md` C-08）：the page declares each table's header row, and only cells inside a table whose header row exactly equals a declared header row count. The guard parses those keys and header rows **from the owner page itself**, then scans the framework source (`shared/`, `skills/`, `templates/`) for re-anchored copies of those keys outside the owner page, its `.specify` mirror, and dated records. Prose mentions and path pointers do not count. Inverse sample: plant one duplicated key row under a declared header in a tmp scan root → red; a same-named key cell under a different header is not counted.

### R-10 — Guard modules and fresh-init fixture（FR-017 / FR-018 / F-08）

**Decision**: three new test modules plus mutation-based inverse samples (none of the existing fixture trees fits):

| Module | Covers |
|---|---|
| `tests/contract/test_pinning_owner_page.py` | owner-page self-declaration, closed sets (7 tokens / 4 forms / 5 anti-patterns), emphasis + observability + boundaries presence, measurement-unit scan with mutation legs |
| `tests/contract/test_pinning_distribution.py` | ambient section both sides, four wiring pointers, pointer resolver with dead-pointer inverse sample, 109 containment, per-file mirror parity, command-copy check, container audit |
| `tests/integration/test_pinning_fresh_init.py` | fresh `copy_local_templates` install carries the three docs byte-identically; generator run produces the live ambient section — precedent `tests/integration/test_context_management_init.py` (`run_generate_instructions` from `tests/script_api.py`) |

All mutation drills copy the real file into `tmp_path` and delete/replace one face; the restored copy must pass. The only guard-literal updates outside these modules are the two section-count pins (R-05).

### R-11 — Glossary state（FR-011）

**Decision**: the entry `Pinning (钉住)` already exists (`auto` / `proposed`, `.specify/glossary.md:212`, M-03) from the requirements stage; implementation **verifies** it (no duplicate row) rather than re-proposing. The owner page carries the five disambiguations (Anchor / Re-Anchoring / version pinning / Seal `pinned_commit` / prompt-adherence layer tokens), with path anchors `shared/definitions/anchor-definitions.md`, `shared/definitions/re-anchoring-definitions.md`, `pyproject.toml`, `scripts/python/seal-utils.py`, `shared/declarations/facts/prompt-adherence-layers.yaml`.

## 2. Measurements (executed this stage)

| ID | Measurement | Result | Consequence |
|----|-------------|--------|-------------|
| M-01 | `flow-class-check.py --action lookup` | `flow_class: execution`, `source: declaration`, exit 0 | Execution-class gate set unchanged; `## Document Structure` not required (template class condition) |
| M-02 | `ls shared/{definitions,guidelines,patterns} \| grep -i pin` | no match (grep exit 1) | The concept is new; no second owner page exists (A-06 verified) |
| M-03 | `grep -n "Pinning" .specify/glossary.md` | one row, L212, `auto` / `proposed` | R-11: verify, do not re-propose |
| M-04 | Instructions section counts + heading diff | template 41 / live 42; live-only `## Recurring Operational Lessons` | R-05: new counts 42/43; guard literals updated same batch |
| M-05 | `sync-mirrors.py --check` | rc 0; templates 23 / skills-external 456 / skills-internal 140 / agents 20 / scripts 137 / shared 134 files byte-identical | Mirror criterion is "no NEW drift"; baseline is zero-drift |
| M-06 | `regen-command-copies.py --check` | rc 0 | Command-copy criterion is "stays rc 0" |
| M-07 | `surface-interface-check.py --action inventory` | `surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0`; one `generated_at` line | R-08: freeze member rows + coverage, exclude `generated_at` |
| M-08 | `skill-shape.py skills/external/create-skills/SKILL.md --quiet` | exit 0 | The touched `SKILL.md` starts shape-green; must stay exit 0 after the one-line edit |
| M-09 | Touchpoint sizes | 109 owner 186 lines / 20,601 B; `commands/skills.md` 95 / 8,751 B; `commands/instructions.md` 80 / 8,821 B; `create-skills/SKILL.md` 178 / 20,212 B; `constraint-placement.md` 48 / 5,453 B; `framework-map.md` 69 / 17,035 B | One-line edits stay within every budget; no restructuring is owed |

## 3. Codebase findings (delegated exploration)

| ID | Finding | Consequence |
|----|---------|-------------|
| F-01 | `templates/instructions-template.md` carries 41 `##` sections; existing summary+pointer precedents at L59（One Source Of Truth）and L108（Surface Interface Classification） | R-05 shape: one summary paragraph + pointers |
| F-02 | Section-count guard lives in `tests/contract/test_fast_fail_discipline.py:781-782` (`TPL_EXPECTED` / `LIVE_EXPECTED`); the section-propagation guard (`test_instructions_section_propagation.py`) requires every template heading to exist in live | Both sides move in the same change; the propagation guard turns green only after the live regenerate |
| F-03 | `generate-instructions.sh` reconciles **whole sections, additively**; budget report is advisory (always exit 0); `INSTRUCTIONS_BUDGET_BYTES=43008` | Live section lands via the generator, never by hand-editing; budget leg unaffected |
| F-04 | `sync-mirrors.py` pairs: `shared→.specify/shared`, `templates→.specify/templates`, `skills/external→.specify/skills`, …; `--check` exits 2 on drift | Mirror Obligations table enumerates every pair this feature touches |
| F-05 | `templates/commands/*` fan out only to per-tool copies via `regen-command-copies.py`（`.specify/templates/commands/` is retired） | Command wiring ends with a regen + `--check` rc 0 |
| F-06 | `tests/contract/test_mirror_parity_suite.py` derives pairs from `MIRROR_PAIRS`; `test_decision_tension_validator.py` carries the parametrized inverse-sample pattern; `test_fast_fail_discipline.py` pins wiring pointers with an `INSTANCE_POINTS` dict | Reuse these shapes rather than inventing new guard mechanics |
| F-07 | `surface-interface-check.py` derives the single inventory; `pre-analyze-check.py --stage plan` also runs ownership checks (`runtime-stack-row`, `premise-undecided`, `inherited-blocker`) | The plan carries an Execution Premises table and a declared (empty) dependency set |
| F-08 | Fresh-init precedent: `tests/integration/test_context_management_init.py` — `copy_local_templates` with `get_resource_path` monkeypatched to the repo, `git init`, then `run_generate_instructions` (helper in `tests/script_api.py`) | The pinning fresh-init leg follows this exact route; init alone does **not** generate instructions |
| F-09 | `validate-decision-tensions.py --spec <dir>` enforces the six-field grammar, `T-NNN` ordering, the rejection forms and `expected_sacrifice` → declared SC-source mapping | T-001 / T-002 are written in the owner's line grammar with SC-bound sacrifices |

## 4. Decisions not taken from the user (recorded, not asked)

- Research dispatches were read-only; their transcripts are not artifacts. The two exploration dispatches omitted the fast-fail injection clause — disclosed in `test-evidence/plan-audit.md`（the delegated same-author audit dispatches do carry it).
- No standalone `docs/` change is planned: the deliverables are framework-distributed `shared/`, `skills/` and `templates/` material; `docs/` is this repository's non-shipped development documentation（A-07）.