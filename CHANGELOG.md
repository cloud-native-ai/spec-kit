# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added

- **Feature 086 (efficient test execution — concurrent by default)**: parallel-first test runner (`--serial`, `--workers N|auto`, automatic serial inside an already-parallel worker, named serial fallback on the stderr header; `--names-out`, exit codes and comment-only `comm -13` preserved). The test-execution-efficiency principle lands as `shared/guidelines/test-execution-efficiency.md` with pointers from constitution/instructions and the generator; the driver budget ledger parses the parallel switches. 085's Goal/Team and concurrency mechanisms are preserved. Requirements: `.specify/specs/086-efficient-test-execution/requirements.md`.
- **Feature 083 (meta-skill governance: mechanism/policy separation + skill-reference normalization)**: framework owners `shared/definitions/mechanism-policy-definitions.md` and `shared/definitions/skill-reference-definitions.md`, one judgement line and one skill-reference line in each of the five meta-skill consumers (`create-skills`, `improve-skills`, `merge-skills`, `coaching-skills`, `run-skills`), pinned by eleven contract modules under `tests/contract/` and the fixture `tests/fixtures/skill-reference/normalization-matrix.json`.
- **Feature 084 (harness triple structure)**: declaration layer `shared/declarations/` (`contract.yaml`, `facts/*.yaml`, `exclusions/*.yaml`), `scripts/python/declaration_reader.py` and `scripts/python/harness-triple-check.py` (`coverage` / `verify` / `lookup`); prose owners keep the criteria and gain pointers; owned by `shared/definitions/harness-triple-definitions.md`; the engine reaches an existing gate host behind an opt-in flag.
- **Feature 081 (acceptance hardening)**: `closure-acceptance-check.py` (accept/block, seven-literal closed reason set, read-only `--audit-existing`), fixtures under `tests/fixtures/acceptance-hardening/` and contract suites pinning the three gate call sites, four-segment review + Acceptance Reality Check, line-state `blocked` + eight dispositions, and the acceptance schema owner `shared/workflow/acceptance-hardening.md` with its guard.
- `create-pages`: Hugo Book theme (`alex-shpak/hugo-book` v0.14.0) vendored offline under `docs/themes/book` via `scaffold-hugo.py --action theme --fetch` (built-in layouts remain fallback); navigation completion (sidebar order, labels, collapse, section landing pages via Hugo cascade/mounts); local builds run in the CI image (`--runner auto|docker|local`, `--hugo-image`, `SPECKIT_HUGO_IMAGE`, `--action image`).
- `/speckit.docs` command: documentation-space reconcile engine (six-type taxonomy, uppercase special-name registry, notes lifecycle, docs-utils engine). See ADR-0001.
- Docs-sync evaluation step (`## Documentation`) on all 14 complex commands.

### Changed

- **Feature 081 (acceptance hardening)**: `/speckit.implement` runs the closure checker before `Planned → Implemented` (a `block` lands `Blocked`, never `Implemented`); `/speckit.review` before `Implemented → Ready for Review` (four segments plus ARC; a `block` refuses with a named condition); the `sdd-loop-driver` closure/merge step uses `--gate-cmd` (`block` records `closure-blocked` then line `blocked`; input errors record `closure-input-error` and leave state unchanged). `line-registry.py` admits `blocked`; vocabulary owners align on `Blocked` with the narrow `Implemented → Blocked` audit-correction exception; the four `blocked` literals are reconciled in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary.
- `create-pages`: built-in layouts use `.Site.Language.Lang` (Hugo ≥ 0.158 removed `.Site.Language.Locale`).
- `docs/` reorganized to the six-type taxonomy (tutorials / concepts / reference / decisions / contribute / tasks + notes, archive).
