# Feature Reference — 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）

**Branch**: `120-pinning-methodology` | **Date**: 2026-12-02
**Spec**: `.specify/specs/120-pinning-methodology/requirements.md`（21 FR / 8 SC / 4 STR）
**Registry row**: `.specify/features.md` · **Detail**: `.specify/features/120-pinning-methodology.md`（当前状态 Ready for Review；plan 阶段历史值 Draft → Planned）

## Binding

- **Feature ID / name**: 120 / Pinning Methodology（钉住方法论）— standalone feature（not a slice of Feature 109）.
- **Why not 109**: 109 owns "how adherence is evaluated"（read-only, red line against new stores/scores）；this feature owns "how rules are pinned"（authoring methodology + distribution wiring）. The two connect by boundary pointers only（A-01；clarify ruling 2026-12-02）.
- **Status note**: this plan-stage artifact advanced `Draft → Planned`; the current feature status is Ready for Review (historical ceiling note retained).

## How this plan maps to the feature

| Key change（feature detail） | Plan artifact | Delivery form |
|---|---|---|
| 1. Owner page | `contracts/owner-page.contract.md` + `contracts/layer-model.contract.md` | `shared/definitions/pinning-definitions.md`（+ mirror） |
| 2. Guidance | `contracts/guidance-patterns.contract.md` C-18/C-19 | `shared/guidelines/pinning-guidelines.md`（+ mirror） |
| 3. Pattern set A–E | `contracts/guidance-patterns.contract.md` C-20…C-22 | `shared/patterns/pinning-pattern.md`（+ mirror） |
| 4. Ambient section | `contracts/distribution.contract.md` C-29/C-30 | `templates/instructions-template.md` + generated `.specify/instructions.md` |
| 5. Surface wiring and registration | `contracts/distribution.contract.md` C-31, C-32（接线）；C-33, C-34（登记 / 镜像 / fresh-init） | `create-skills/SKILL.md`, `constraint-placement.md`, `commands/skills.md`, `commands/instructions.md` + per-tool copies |
| 6. Boundary and guards | `contracts/boundaries.contract.md` + `contracts/guards.contract.md` | exactly one line in the 109 owner page; three new test modules |

## Delivery surfaces and mirror map

| Framework source | Mirror / generated copy | Mechanism |
|---|---|---|
| `shared/definitions/pinning-definitions.md` | `.specify/shared/definitions/pinning-definitions.md` | `sync-mirrors.py`（pair `shared`） |
| `shared/guidelines/pinning-guidelines.md` | `.specify/shared/guidelines/pinning-guidelines.md` | same |
| `shared/patterns/pinning-pattern.md` | `.specify/shared/patterns/pinning-pattern.md` | same |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md` | same |
| `shared/definitions/prompt-adherence-definitions.md` | `.specify/shared/definitions/prompt-adherence-definitions.md` | same（one-line addition only） |
| `templates/instructions-template.md` | `.specify/templates/instructions-template.md` | same（pair `templates`） |
| — | `.specify/instructions.md`（live） | `generate-instructions.sh` additive whole-section reconcile |
| `skills/external/create-skills/SKILL.md` | `.specify/skills/create-skills/SKILL.md` | `sync-mirrors.py`（pair `skills/external`） |
| `skills/external/improve-skills/references/constraint-placement.md` | `.specify/skills/improve-skills/references/constraint-placement.md` | same |
| `templates/commands/skills.md`, `templates/commands/instructions.md` | per-tool copies（`.claude/commands/`, `.qoder/commands/`, `.github/prompts/`, `.opencode/command/`, …） | `regen-command-copies.py`（no `.specify/templates/commands/` mirror — retired） |
| `tests/`, `test-evidence/`, `notes/` | none — no mirror / no distribution duty（SC-004(d)） | not distributed; registered as no-mirror surfaces |

Distribution to downstream projects rides the existing publish → install → `specify init` / refresh flow（A-07 / FR-017）；the fresh-init fixture is `tests/integration/test_pinning_fresh_init.py`.

## FR → clause map

| FR | Clauses |
|----|---------|
| FR-001 owner page + self-declaration | owner-page C-01 |
| FR-002 object, definition, pin-not-first-definition | owner-page C-02 |
| FR-003 closed layer model + mechanism owners | layer-model C-12, C-13 |
| FR-004 closed pin forms + admission | layer-model C-14 |
| FR-005 disclosure + priority | owner-page C-03/C-04；layer-model C-15 |
| FR-006 emphasis boundary | owner-page C-05 |
| FR-007 closed anti-pattern list | owner-page C-06 |
| FR-008 observability criterion | owner-page C-07 |
| FR-009 109 division + one-line containment | boundaries C-23, C-24, C-25；guards C-42 |
| FR-010 XXII/XIV boundaries | boundaries C-26, C-27 |
| FR-011 bilingual + disambiguation + glossary | owner-page C-09；layer-model C-12；boundaries C-28 |
| FR-012 guidance | owner-page C-10（阈值字面量禁令面，A-04）；guidance-patterns C-18, C-19 |
| FR-013 pattern set | guidance-patterns C-20, C-21, C-22 |
| FR-014 ambient section + guard literals | distribution C-29, C-30 |
| FR-015 skills surfaces + shape gate | distribution C-31 |
| FR-016 command templates + copies | distribution C-32 |
| FR-017 framework map + mirrors + fresh init | distribution C-33, C-34 |
| FR-018 guards with inverse samples | guards C-37, C-38, C-39, C-40, C-41, C-42, C-43, C-44；owner-page C-08 |
| FR-019 zero new machinery | owner-page C-10；distribution C-35, C-36；guards C-41 |
| FR-020 closed sets growth rule | layer-model C-16, C-17；owner-page C-06, C-11；guidance-patterns C-20 |
| FR-021 pointer resolvability | guidance-patterns C-21；guards C-40 |

## SC → evidence map

| SC | Path | Evidence source |
|----|------|-----------------|
| SC-001 owner page single definition with mutation legs | final | `test_pinning_owner_page.py` per-face assertions + mutation drills, recorded in `test-evidence/`（SC-001 Source） |
| SC-002 no second functional definition + inverse sample | final | counting-unit scan（C-08/C-39）+ planted-duplicate inverse sample |
| SC-003 guidance + patterns usable | final | C-18…C-22 assertions + example pointer resolution |
| SC-004 distribution landed | final | ambient both sides, four wiring pointers, per-file mirror parity, fresh-init fixture, no-mirror registrations（C-29…C-34；C-33 含 (d) 三面登记） |
| SC-005 boundary mutual reference | supporting | 109 containment guard（C-24/C-42）+ 109's existing suites with zero new failures against the implementation-entry failed-name baseline（C-43 criterion） |
| SC-006 zero new machinery | supporting | container audit covering FR-019's member set（C-41 frozen lists, empty allowed delta）+ shape gate + instructions guards |
| SC-007 pointers resolvable | supporting | C-40 resolver + dead-pointer inverse sample |
| SC-008 dogfooding self-proof | supporting | this feature's own four linked surfaces（owner → ambient → wiring → guard）, recorded in `test-evidence/` |

## Out of scope（unchanged）

Zero new members of FR-019's closed member set（the enumeration is owned by FR-019）；no change to 109's reading semantics beyond the single pointer line；no `docs/` site content；dated records untouched.