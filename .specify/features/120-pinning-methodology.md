# Feature Detail: Pinning Methodology（钉住方法论）

**Feature ID**: 120
**Name**: Pinning Methodology（钉住方法论）
**Description**: 把「钉住（Pinning）」从散落于既有 skill 实践中的隐性做法显性化为正规、可判定的方法论（definitions → guidelines → patterns 三层成文），并与 Feature 109 的提示遵从度评价以边界互引统一：本特性定义「怎么钉」，109 定义「怎么评价」；经既有分发面（技能创作 / 改进面、instructions 常驻节、命令模板、框架地图、镜像与 init）落地，零新增命令 / 技能 / 存储 / 评分 / 阻断扫描。
**Status**: Draft
**Created**: 2026-12-02
**Last Updated**: 2026-12-02

## Overview

Standalone Feature registered at the clarify checkpoint (2026-12-02, Mode A on line `120-pinning-methodology`). Motivation: in progressive-disclosure execution flows an agent may ignore a piece of text and the rules inside it; how a rule is placed across disclosure layers decides when it is disclosed and which copy wins — but the repository carried that know-how only as scattered practice inside `improve-skills` references. This feature names the discipline, gives it one decidable owner page, executable guidance, and a reusable pattern set, and wires those documents into the framework's existing distribution surfaces.

Scope boundary: methodology documents, pointer wiring on existing surfaces, and test-layer guards only. Feature 109's read-only evaluation semantics, catalog, blind-spot register and red lines are unchanged (at most one cross-reference pointer line); no new `/speckit.*` command, skill, store, collector, score, scanner or network face.

Binding adjudication (recorded in `requirements.md` § Assumptions & Decisions A-01 and § Clarifications › Session 2026-12-02（clarify）): create a new Feature rather than extend 109 — 109 owns how adherence is evaluated (read-only consumer with a red line against new stores/scores), while this feature owns how rules are pinned (authoring methodology); no topical sibling exists under 109 (binding-precedent evidence favours create); candidates 013 / 008 / 111 were checked and excluded. The ID follows the repository's shared spec/branch number space (Feature 116 precedent; numbers 115 / 117 / 118 / 119 are held by parallel lines), so the spec number 120 is the Feature number. The index row, this detail file and the `Related Feature` binding landed in the same batch.

## Latest Review

- **2026-12-02 — clarify (Mode A, self-adjudicated)**: same-author coverage scan delegated to three fresh-context read-only detectors (disjoint scopes: linkage/assumptions/terminology, scenarios/edge cases, requirements/success criteria). Five self-adjudications integrated into `requirements.md`: (1) new Feature 120 registered `Draft` — index row + this detail file, `Related Feature` bound, no reverse edit to Feature 109's detail (standalone feature, not a slice); (2) FR-009's 109-side containment comparand pinned to the single framework-source file `shared/definitions/prompt-adherence-definitions.md`; (3) FR-015's improve-skills entry pointer pinned to `skills/external/improve-skills/references/constraint-placement.md`; (4) US2's sampling-based restatement check replaced by the mechanical SC-002 counting-unit scan with an inverse sample; (5) the container-audit comparand in FR-018/SC-006 pinned to the `surface-interface-check.py --action inventory` member list plus store/scanner/network inventory, allowed delta empty. In-passing repairs disclosed in the stage record: bare guard basenames normalized to repo-relative paths (FR-008 / FR-015 / FR-017) and the Seal/version-pinning disambiguation targets given resolvable anchors (FR-011). Validator `status: ok` 0 error / 0 warning (`doc-order` pass), pre-analyze `--stage requirements` `decision=pass` errors 0, registry guards green. Evidence: `.specify/specs/120-pinning-methodology/test-evidence/`.
- **2026-12-02 — requirements stage**: `requirements.md` authored — 21 FR / 8 SC / 4 shared strings; 5 user stories / 18 acceptance scenarios / 9 edge cases / 10 adjudicated assumptions; Flow Class `execution`. Gates: validator `status: ok` (0/0), pre-analyze `--stage requirements` `decision=pass` (errors 0 / 4 expected missing-path advisories). Requirements-quality checklist landed at `checklists/requirements.md` (all items pass).

## Key Changes

1. **Owner page** `shared/definitions/pinning-definitions.md` — the single source of truth: the pinned object and the definition of pinning, the composed layer model, the closed pin-form set, disclosure/priority semantics, the emphasis boundary, the anti-pattern list, the read-only observability criterion, the boundaries with 109 / XIV / XXII and the four terminological disambiguations.
2. **Guidance** `shared/guidelines/pinning-guidelines.md` — executable authoring guidance: when (and when not) to pin, layer selection by rule type and consumption moment, how many times, how to verify “no longer ignored”, co-existence with the L1 budget, and when to switch to an L3 executable pin.
3. **Pattern set** under `shared/patterns/` — five reusable patterns (A–E): L1 contract line + L2 anchor + L3 script; cross-layer pointer-form repetition with a single source of truth; problem-time pointing; contract-inline vs descendable-content decision; anti-patterns and repairs — each with applicability criteria and a real, resolvable in-repo example.
4. **Ambient section** `## Pinning (钉住)` — one summary+pointer section in `templates/instructions-template.md` and the generated live `instructions.md`, obeying the existing byte budget and section-count guards (guard literals updated in the same batch).
5. **Existing-surface wiring** — one entry pointer each in `skills/external/create-skills/SKILL.md` and `skills/external/improve-skills/references/constraint-placement.md`; one pointer each in `templates/commands/skills.md` and `templates/commands/instructions.md`, with per-tool command copies regenerated byte-identically.
6. **Boundary and guards** — Feature 109 gains exactly one cross-reference pointer line in its framework-source owner page (containment-decidable byte diff); deterministic guards in `tests/` cover the owner page's declared faces, the closed sets, absence of a second functional definition, pointer resolvability, mirror parity, the wired surfaces and a zero-new-mechanism container audit — each with an inverse sample.

## Implementation Notes

- **Zero new machinery**: no new command, skill, store, collector, scoring surface, blocking scanner or network access. Executable pins are implemented only inside the existing gate/test mechanisms (Principle IX; requirement FR-019).
- **Two Hats**: every edit lands in framework sources (`shared/`, `skills/`, `templates/`); `.specify/` copies are generated mirrors (never hand-edited) and distribution rides publish → install → `specify init` (requirement A-07).
- **Budget owners unchanged**: the L1 budget and shape gate stay with `skills/external/improve-skills/scripts/skill-shape.py`; the instructions byte budget and section-count guard stay with the existing generation/guard mechanism. The methodology carries no threshold literals (A-04).
- **“Emphasis” is problem-time restatement, not duplication**: re-stating a rule's concrete contract sentence at its decision point is the only admitted emphasis form; copying the same content into several places is measured to reduce adherence and is an anti-pattern (A-02 / FR-006).
- **Pointer discipline**: every new pointer is a repository-relative path (plus § anchor where needed) and must resolve at landing time; titles are addresses, so a renamed heading updates all references in the same batch (FR-021).

## Future Evolution Suggestions

- After the methodology has been exercised on several features, measure whether the pinning guards catch real regressions before deciding whether any additional existing-surface wiring is warranted — no new scoring or blocking surface.
- A `docs/` site treatment is out of the delivery surface; evaluate a docs-sync pass only after implementation lands.

## Related Files

- `.specify/specs/120-pinning-methodology/requirements.md` — this feature's spec (21 FR / 8 SC; Flow Class `execution`)
- `.specify/specs/120-pinning-methodology/checklists/requirements.md` — requirements-stage quality checklist
- `.specify/specs/120-pinning-methodology/test-evidence/` — requirements and clarify stage evidence (validator, pre-analyze, flow-class lookup, glossary conflict check, delegated detection record)
- `.specify/features/109-prompt-adherence.md` — boundary feature (how adherence is evaluated; cross-referenced, not modified in this stage)
- Planned deliverables (not yet created): `shared/definitions/pinning-definitions.md`, `shared/guidelines/pinning-guidelines.md`, `shared/patterns/` additions

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-02 | requirements | Draft | 21 FR / 8 SC / 4 STR; validator ok 0/0; pre-analyze requirements pass 0 error / 4 expected advisories; quality checklist all pass |
| 2026-12-02 | clarify | Draft | Feature 120 registered — index row (Draft) + this detail file + spec `Related Feature` binding; five self-adjudications integrated; validator ok 0/0 (`doc-order` pass); pre-analyze pass 0 error; registry guards green |