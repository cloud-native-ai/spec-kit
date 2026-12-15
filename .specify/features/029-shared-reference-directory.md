# Feature Detail: Shared Reference Directory

**Feature ID**: 029  
**Name**: Shared Reference Directory  
**Description**: Reclassify `sdd-workflow` from a (non-invocable) skill into a dedicated shared reference directory (`shared/workflow` → `.specify/shared/workflow`) copied wholesale at init like templates/scripts, retained across re-init, with a `.specify/` path-rewrite rule; remove it from the skills registry/count/symlinks and rewrite ~100 references, with a zero-`sdd-workflow`-reference acceptance gate.  
**Status**: Implemented  
**Created**: 2026-07-14  
**Last Updated**: 2026-07-14

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 029（Shared Reference Directory）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 029（Shared Reference Directory）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`sdd-workflow` was shipped as a "skill" but self-declares "This skill is NOT invoked directly" — it is really a passive bundle of shared SDD protocol/reference documents (input protocol, feature integration, agent configuration, clarify taxonomy, DfX catalog, ignore patterns, tool definitions, checklist methodology, requirements guidelines, feedback step) that `/speckit.*` commands load on demand to avoid duplicating common logic. Packaging it as a skill has real costs: it appears in the invocable skill list (mis-invocation risk), pollutes the skills registry and namespace, is symlinked into every tool's skills directory, and confuses maintainers about whether it is a skill or a document library.

This feature moves those documents out of `skills/` into a first-class **shared reference directory** — source `shared/workflow`, installed `.specify/shared/workflow` — copied wholesale at `init` exactly like the existing `templates/`/`scripts/` core assets, retained across re-init, and reached via a `.specify/` path-rewrite rule. `sdd-workflow` is removed from the skills registry/count and all skills symlinks, and the ~100 existing references are rewritten to the new location. The acceptance gate is a repository-wide `sdd-workflow` search returning zero live matches (no runtime dead links).

## Latest Review

Requirement `028-sdd-workflow-refactor` drafted via `/speckit.requirements` and clarified via `/speckit.clarify` (Mode A). Two decisions resolved: (1) create new **Feature 029 "Shared Reference Directory"** rather than binding to Skills Command (013) or Workspace Versioning (024), because this introduces a distinct new asset class plus retention/path-rewrite pipeline; (2) the shared directory name is **`.specify/shared/workflow`** (source `shared/workflow`) — clearest English, with the `workflow/` subdir leaving room for future shared families. Spec has 4 user stories (P1 remove pseudo-skill, P1 relocate shared refs, P1 zero dangling references, P2 consistent form + docs), 12 FRs, 6 SCs, and no remaining `[NEEDS CLARIFICATION]` markers.

**Planned (2026-07-14)** via `/speckit.plan`. Design confirmed the refactor reuses five existing *source → `.specify/`* precedents with no new architectural pattern: (1) wheel `force-include` (`"shared" = "specify_cli/shared"`), (2) init `shutil.copytree` copy block (shape of the `skills`/`agents` blocks), (3) `_CORE_SPECIFY_ASSETS` retention (`".specify/shared"`), (4) a new `rewrite_paths()` rule `shared/ → .specify/shared/` with the existing negative-lookbehind guard, (5) reference rewrite in two forms — command templates root-relative (`shared/workflow/...`), skills installed-absolute (`.specify/shared/workflow/...`), no mixing. Exact inventory: 10 reference docs relocated; ~38 source referrers (17 command templates + `skills-template.md` + 20 sibling skills) + 4 docs; the `.specify/` mirror is regenerated. `sdd-workflow` removal from the skills registry/count/symlinks falls out of deleting `skills/sdd-workflow/` + regenerating instructions (no new symlink surface for `shared/`). Artifacts: plan.md, data-model.md, contracts/ (install-copy, path-rewrite, reference-rewrite, skill-removal, zero-reference-gate), quickstart.md. Constitution Check: all 7 principles Pass; Complexity Tracking N/A.

## Key Changes

1. Remove `sdd-workflow` as a skill: delete its source skill directory and ensure absence from the installed skills dir and all compatibility skills symlinks.
2. Remove `sdd-workflow` from the skills registry table, the skill count, and any skill-discovery listing.
3. Relocate the ten shared protocol documents to `shared/workflow` (installed `.specify/shared/workflow`), preserving content.
4. Copy `shared/` at init like other core assets; add `.specify/shared` to the retained core-asset list; add a `shared/ → .specify/shared/` path-rewrite rule.
5. Rewrite ~100 references — command templates to root-relative `shared/workflow/...`, skills to installed absolute `.specify/shared/workflow/...`, no mixing.
6. Update user-facing docs to describe the shared reference directory rather than a skill.
7. Ensure packaging/release logic bundles `shared/`; final acceptance gate: zero live `sdd-workflow` references.

## Implementation Notes

- Reference-rewrite volume is large but mechanical; the real risk is a missed reference causing a runtime dead link — hence the zero-`sdd-workflow`-reference grep gate (historical/archival content such as `docs/history/`, this spec, and the proposal are excluded).
- Two reference forms by convention: command templates use root-relative paths (rewritten with the `.specify/` prefix at install), skills use hard-coded installed absolute paths. Do not mix the two.
- The installed `.specify/` mirror is regenerated from source; source changes must fully propagate so no `sdd-workflow` remnants survive regeneration.
- Concrete CLI/packaging touchpoints (init copy block, `_CORE_SPECIFY_ASSETS`, `_rewrite_paths`, `pyproject.toml` wheel force-include, release enumeration) are to be settled during `/speckit.plan`.

## Future Evolution Suggestions

- Introduce additional shared reference families under `shared/` (beyond `workflow/`) as more cross-command protocols emerge.
- Add a CI check that fails on any new `skills/sdd-workflow` reference or on pseudo-skills (skills whose body declares they are not invocable).

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/029-shared-reference-directory.md

## Status Tracking

- **Draft**: Requirement specified and clarified (028-sdd-workflow-refactor).
- **Planned**: plan.md, and any supporting design artifacts exist; Constitution Check has no unjustified Fail rows.
- **Implemented**: tasks.md has zero open `[ ]` rows and verification.md records a status row per Success Criterion. (current)

**Implemented (2026-07-14)** via `/speckit.implement`. Outcome: 10 shared protocol docs relocated (`git mv`) to `shared/workflow/`; `sdd-workflow` deleted as a skill (source + `.specify/skills/` mirror + all symlink surfaces) and skill count decremented 20→19; packaging (`"shared"="specify_cli/shared"`), `copy_local_templates` copy block, `_CORE_SPECIFY_ASSETS` retention, and the `shared/ → .specify/shared/` `rewrite_paths` rule all added; ~38 source references + 70 generated per-agent command files rewritten to the shared location (root-relative in templates, `.specify/shared/workflow/` in skills/generated commands); the guard-list and `NON_DECLARABLE` test set purged of `sdd-workflow`; `.specify/` mirror regenerated. Zero-reference gate passes (0 live matches outside historical/spec exclusions). pytest: 104 failed / 643 passed (baseline 104/622) — 0 new failures; the lone regression (`test_core_assets_detectable_in_multi_assistant_project`) was fixed by adding `shared/workflow/` to the `make_resource_with_skills` fixture. SC-001..006 all pass (see verification.md).
- **Ready for Review**: deferred tasks resolved/waived; review evidence produced.
- **Completed**: final acceptance.

## Related Specifications/Requirements

- Specification: .specify/specs/028-sdd-workflow-refactor/requirements.md
  Quality Checklist: .specify/specs/028-sdd-workflow-refactor/checklists/requirements.md
