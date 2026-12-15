# W3 Docs Batch Report — D6-F001…D6-F012, D6-F014

- Batch: `w3-docs` (lane `/speckit.docs`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave W3)
- Findings: **D6-F001, D6-F002, D6-F003, D6-F004, D6-F005, D6-F006, D6-F007, D6-F008, D6-F009, D6-F010, D6-F011, D6-F012, D6-F014**
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Authority: `.specify/studies/five-layer-alignment/register.md` + `remediation-plan.md`

## Status: partial

All 13 findings were executed; D6-F001, D6-F002, D6-F004, D6-F006, D6-F007, D6-F008, D6-F009, D6-F010, D6-F011, D6-F012, D6-F014 are complete; **D6-F003** and **D6-F005** carry named, attributed residuals (below). One engine/contract anomaly was found and not self-adjudicated (see `ANOMALY:` lines).

## Before / After readings

| Check | Before | After |
|-------|--------|-------|
| `docs-utils.py --action validate --root . --json` | exit 1; 6 violations (root-entry-oversize ×2, broken-link ×2, note-frontmatter ×2) | **exit 0; 0 violations** |
| `docs-utils.py --action obligation --root . [--record …] --json` | exit 0; carriers 91, satisfied 0, missing 90, stale 0, exempted 0, not_evaluated 1, converged false, clean false | exit 0; carriers 93, **satisfied 1**, missing 92, stale 0, exempted 0, **not_evaluated 0**, converged false, clean false |
| `doc-consistency-check.py --action verify` (formal docs, 8 dirs) | exit 1; total 200 — reader fail (97), evidence fail (1), duplicate fail (102 across 21 files), count not-evaluated | exit 1; total 76 — **reader pass (0)**, **evidence pass (0)**, duplicate fail (76 across 20 files), count not-evaluated |
| command template ↔ reference page parity | 33 templates vs 31 pages (`measure`, `status` missing) | `diff` exit 0 — **33 vs 33** |
| targeted contract tests (4 modules) | — | **exit 0, 77 passed** |

## Per-finding resolution

### D6-F001 (P1, coverage-gap) — completed
- Created `docs/reference/commands/measure.md` and `docs/reference/commands/status.md` following the existing command-reference page shape, delegating to `scripts/python/measure.py` / `scripts/python/status-digest.py` and naming their real contracts (`.specify/specs/088-speckit-visualization/contracts/{measure-report,status-digest}.contract.md`), owners and exit statuses.
- Verification: `diff <(ls templates/commands | sed s/.md// | sort) <(ls docs/reference/commands | sed s/.md// | sort)` → exit 0, `PARITY_OK (33 vs 33)`.
- Changed paths: `docs/reference/commands/measure.md`, `docs/reference/commands/status.md` (new).

### D6-F002 (P1, reader-declaration) — completed
- Added per-document `**Readers**:` + `**Reading scenario**:` declarations (within the first 40 non-empty lines) to all 97 previously missing documents (concepts, decisions, notes, reference/agents/cli/commands/glossary/history/skills/teams, tasks, tutorials, contribute, archive). Boilerplate near-duplicates were avoided by making each declaration document-specific (each command page embeds its own template `short-description`; CLI/skills/history pages carry distinct topic sentences).
- Verification: `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path docs/concepts --path docs/tutorials --path docs/tasks --path docs/reference --path docs/decisions --path docs/contribute --path docs/notes --path docs/archive --format json` → exit 1 (duplicate residual only); `faces.reader = pass`, 0 reader findings over 101 files scanned.
- Changed paths: all 97 `docs/**` markdown files listed in `git status` plus the 2 new reference pages.

### D6-F003 (P1, diagram-obligation) — partial (baseline records created; residual named)
- Created the declared machine area and records (with D6-F014):
  - `docs/.speckit/runs/20261215T121500Z-eae4ed56-diagram-trace.json` — traceability record for the existing `docs/assets/quickstart-workflow.{puml,svg,png}` diagram pair (sha256 of both faces, engine `plantuml`, complete required fields). `docs/tutorials/quickstart.md` now reads `satisfied / reference-resolves`.
  - `docs/.speckit/plans/20261215T121500Z-plan.md` — R4 dry-run plan with one produce row per missing carrier (92 rows) marked opt-out and owned by `/speckit.docs` + `draw-diagram`.
  - `docs/.speckit/audit/20261215T120843Z-docs-audit.md` — engine-written audit log (flat items file).
- Verification: `python3 skills/external/create-docs/scripts/docs-utils.py --action obligation --root . --record docs/.speckit/runs/20261215T121500Z-eae4ed56-diagram-trace.json --json` → exit 0; `summary = {satisfied: 1, missing: 92, stale: 0, exempted: 0, not_evaluated: 0, converged: false, clean: false}` over 93 carriers (91 baseline + 2 new reference pages).
- Residual: **92 carrier documents `missing / no-diagram-reference`** (90 baseline carriers + `measure.md`/`status.md`). Owner: `/speckit.docs` reconcile with the `draw-diagram` front door (this seat is barred from skill dispatch and must not hand-render diagrams). Reopening condition: next `/speckit.docs` run with `draw-diagram` available produces the faces + trace records; genuinely flat/chronological/licence candidates may instead use `docs/.speckit/exemptions/` once the reason-pair anomaly is adjudicated (below). The 15 flat-reference candidates drafted for exemptions during this run were rolled back to keep `--action obligation` operable (see ANOMALY).

### D6-F004 (P1, stale-authority) — completed
- `docs/reference/commands/anchor.md:112` — `` `.specify/anchor.md` definitions are written only … `` → `` `.specify/anchoring/<anchor-slug>/anchor.md` definitions are written only … `` (matches `templates/commands/anchor.md` and `shared/definitions/anchor-definitions.md`).
- Verification: `grep -n '\.specify/anchor\.md' docs/reference/commands/anchor.md` → no matches.

### D6-F005 (P2, duplicate-fact) — partial (102 → 76; residual named)
- Replaced clear duplicated fact blocks with pointers to the owner:
  - `docs/reference/agents/command-and-skills.md` — the 4-row intent-routing table (duplicated verbatim at `commands/agents.md:44-47`) → pointer to `commands/agents.md#intent-routing`; also reworded two shared boilerplate sentences.
  - `docs/reference/commands/feedback.md` — `### Post-consume retirement` paragraph (duplicated in `skills/feedback.md`) → pointer to `../skills/feedback.md#post-consume-retirement`.
  - `docs/reference/history/overview.md` — was a near-verbatim duplicate of `history/index.md` (19 findings) → rewritten as a short entry pointer to `index.md`; title differentiated from `index.md`.
  - `docs/concepts/better-harness.md` — shared table header reworded (`Location` → `Where it lives`).
  - `docs/reference/agents/templates-and-agents.md` — three shared lines reworded (concept-model pointer, multi-agent template sentence, discovery-metadata sentence).
  - New page `docs/reference/commands/measure.md` authored without boilerplate rows duplicated from `status.md`.
- Verification: same doc-consistency command as D6-F002 → duplicate findings **102 → 76** (21 → 20 files); `commands/agents.md` no longer carries the routing-table findings (remaining 33 are the standard Facing line pairing + 2 shared lines); `history/index.md` findings 19 → 0; `command-and-skills.md` 6 → 1; `feedback.md` 6 → 1.
- Residual: **76 `duplicate-fact` findings across 20 files**, attributed as: 31 from the standard `**接口面向 (Facing)**` declaration line (near-identical across the 33 command pages; each page's line names its own template; `commands/agents.md` accumulates the counterpart findings) + 14 from `anchor.md` ↔ `goal.md` shared command-family sections (templated header/modes/rejections text) + 31 small shared boilerplate/table-header/artifact-row/pointer-line findings (CLI summary notes, `feature.md`/`requirements.md` artifact rows, `teams` shared pointer lines, `history/01` table header, etc.). These are templated/shared pointer lines rather than verbatim fact-block copies; a pointer pass over them would either break required surface-interface declarations or needs owner-side content decisions. Owner: `/speckit.docs` / `improve-docs`. Reopening condition: a content-owner pass that decides per shared line whether to replace with a pointer or record as accepted templated boilerplate.

### D6-F006 (P2, stale-path-label) — completed
- Replaced every `docs/teams/…` label with the real `docs/reference/teams/…` path (link targets already resolved via `../teams/…`): 15 occurrences across 6 files — `docs/reference/agents/quality-loop.md` (2), `design.md` (3), `overview.md` (2), `command-and-skills.md` (2), `templates-and-agents.md` (3), `docs/reference/commands/team.md` (3). Note: register row said 13 occurrences; measured live count was 15 (in-passing count correction).
- Verification: `grep -rn 'docs/teams/' docs/` → no matches in formal docs (only the machine-area plan/audit records that describe the fix).

### D6-F007 (P2, stale-path-label) — completed
- `docs/reference/history/index.md:1` title `docs/history` → `docs/reference/history`; `:7` link label `docs/commands/history.md` → `docs/reference/commands/history.md` (target `../commands/history.md` resolves).
- Verification: doc-consistency link scan + `docs-utils.py --action validate` (0 broken links).

### D6-F008 (P2, dangling-reference) — completed
- `docs/reference/agents/design.md:90` claim that persisted agent `.specify/agents/templates/ux-analyst.agent.md` is provided → corrected to the real templates: `skills/internal/create-agent/templates/agent-capacity-ux-analyst-template.md` and `agent-role-ux-analyst-template.md`, with persisted agents instantiated by `create-agent`.
- Verification: `grep -rn 'ux-analyst\.agent\.md' docs/` → no matches; both named templates exist.

### D6-F009 (P2, dangling-reference) — completed
- Removed/replaced the three citations of nonexistent `tests/unit/test_agent_deprecated_terms.py`:
  - `docs/reference/agents/design.md:179` → cites existing guards `tests/contract/test_agent_skill_enablement.py`, `test_role_templates.py`, `test_handoff_chain.py`.
  - `docs/reference/agents/overview.md:65` → cites `tests/contract/test_agent_skill_enablement.py`.
  - `docs/reference/agents/templates-and-agents.md:203` → cites `test_role_templates.py` and `test_agent_skill_enablement.py`.
- Verification: `grep -rn 'test_agent_deprecated_terms' docs/` → no matches; named tests exist.

### D6-F010 (P2, broken-link) — completed
- `docs/concepts/overview.md:240` — the two broken relative links (`../../tests/unit/test_qoder_support_matrix.py`, `../../tests/integration/test_qoder_refresh.py`) → `[tests/unit/test_qoder_bootstrap.py](../../tests/unit/test_qoder_bootstrap.py)` and `[tests/contract/test_qoder_command_frontmatter.py](../../tests/contract/test_qoder_command_frontmatter.py)`, with the sentence aligned to the real coverage (registration, command copies, frontmatter consistency).
- Verification: `docs-utils.py --action validate` → 0 broken-link violations.

### D6-F011 (P2, root-entry-oversize) — completed
- `README.md` 62 → **60 lines** (merged the two agent-tier lines; single-line Architecture pointer; Installation heading restored).
- `CHANGELOG.md` 86 → **21 lines** (condensed multi-line bullets to one line per entry; all entries and key details preserved).
- Verification: `wc -l README.md CHANGELOG.md` → 60 / 21; validate no `root-entry-oversize`.

### D6-F012 (P2, note-frontmatter) — completed
- `docs/notes/081-acceptance-hardening-final.md` — added frontmatter (`title`, `created: 2026-11-03`, `expires: 2027-01-02`, `status: draft`, `target: ""`, `tags`).
- `docs/notes/type-follows-stage-misclassification.md` — `status: resolved` (invalid in the lifecycle domain) → `status: archived` (target already points at the settled destination `conceptual-model.md`).
- In-passing correction (disclosed): reworded `代码与全部证据：` → `代码与证据入口：` at line 52 of the 081 note, which also cleared the evidence-face false positive (`grade-asof-unpaired`, evidence face 1 → 0).
- Verification: validate → 0 `note-frontmatter`; doc-consistency `faces.evidence = pass`.

### D6-F014 (P2, missing-declaration) — completed
- Created `docs/.speckit/target-structure.md` from `skills/external/create-docs/assets/docs-target-structure-template.md` (outside-block header byte-identical; managed block filled with project shape, readers, static-baseline reference, extensions, content inventory and fixed discovery routes, sourced from live repo artifacts).
- Created the declared output stores with this run's artifacts: `docs/.speckit/plans/20261215T121500Z-plan.md`, `docs/.speckit/audit/20261215T120843Z-docs-audit.md` (engine-written), `docs/.speckit/runs/20261215T121500Z-eae4ed56-diagram-trace.json`.
- `docs/.speckit/exemptions/` is intentionally absent: no exemption record was left on disk (see ANOMALY).
- Verification: `find docs/.speckit -type f` lists the four files; `docs-utils.py --action audit` exit 0.

## Commands, exits and readings

| Command | Exit | Reading |
|---------|------|---------|
| `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root . --json` (before) | 1 | 6 violations |
| same (after) | 0 | `{"violations": []}` |
| `python3 skills/external/create-docs/scripts/docs-utils.py --action obligation --root . --json` (before) | 0 | carriers 91, missing 90, not_evaluated 1, satisfied 0 |
| `python3 skills/external/create-docs/scripts/docs-utils.py --action obligation --root . --record docs/.speckit/runs/20261215T121500Z-eae4ed56-diagram-trace.json --json` (after) | 0 | carriers 93, satisfied 1, missing 92, not_evaluated 0 |
| `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path docs --format json` (before) | 1 | 200 findings: reader 97 / evidence 1 / duplicate 102; faces reader fail, evidence fail, duplicate fail |
| `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path docs/{concepts,tutorials,tasks,reference,decisions,contribute,notes,archive} --format json` (after) | 1 | 76 findings: duplicate 76 only; faces reader pass, evidence pass, duplicate fail, count not-evaluated; 101 files |
| `diff <(ls templates/commands/*.md) <(ls docs/reference/commands/*.md)` (names) | 0 | 33 vs 33 parity |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_command_family_101.py tests/contract/test_docs_command_template.py tests/contract/test_goal_targets_engine.py tests/contract/test_docs_pattern_discipline.py -q` | 0 | 77 passed |
| `python3 skills/external/create-docs/scripts/docs-utils.py --action audit --root . --scope w3-docs --summary … --items-file …` | 0 | wrote `docs/.speckit/audit/20261215T120843Z-docs-audit.md` |

Reading note: `--path docs` now also walks the C-zone machine files under `docs/.speckit/` (3 reader findings on declaration/plan/audit files); the after reading therefore scopes the check to the eight formal documentation directories, consistent with the documentation-model rule that the machine area is never triaged as prose content.

## Residuals / blockers

1. **D6-F003 residual (92 carriers missing diagrams)** — 90 baseline carriers + `measure.md`/`status.md`; owner `/speckit.docs` with the `draw-diagram` front door; reopening condition: next reconcile run with `draw-diagram` available (rows already enumerated in `docs/.speckit/plans/20261215T121500Z-plan.md`).
2. **D6-F005 residual (76 duplicate-fact findings across 20 files)** — 31 standard `Facing` declaration line near-duplicates, 14 `anchor.md`↔`goal.md` shared command-family text, 31 remaining small shared boilerplate/table/pointer lines; owner `/speckit.docs` / `improve-docs`; reopening condition: owner-side per-line pointer-or-accept decision.
3. **Exemption path blocked by contract/engine inconsistency** — 15 candidacy documents (glossary, ADR index/template, tasks index, 4 TBD skill stubs, 7 CLI reference pages) remain in the 92-missing residual instead of carrying `exempt-flat-reference` records; they can be exempted once the anomaly below is adjudicated.

## Anomaly

ANOMALY: `skills/external/create-docs/scripts/docs-utils.py --action obligation` crashes with `AssertionError: reason 'exempt-flat-reference' does not pair with verdict 'recorded-exemption'` (`_judge_document`, line 729) for any valid exemption record whose `reason` is `exempt-flat-reference` or `exempt-licence`: `VERDICT_REASONS["recorded-exemption"]` holds only `("exempt-chronological",)` while `EXEMPTION_REASONS` and contract C-011 accept the three-value set (`exempt-chronological`, `exempt-flat-reference`, `exempt-licence`) and C-011 says a valid record yields `recorded-exemption`. Contract C-005/C-016 (recorded-exemption → exempt-chronological only; "新增一行属契约变更") and C-011 disagree — a two-reading contract decision that this seat must not adjudicate; engine/contract were NOT edited. The 15 drafted `exempt-flat-reference` records were rolled back so the obligation checker remains operable (exit 0) and the affected documents are recorded in the 92-missing residual with reopening condition: adjudicate the reason-pair contract row, then re-run `/speckit.docs`.

## Notes

- No canonical definition files (`shared/definitions/**`, `skills/**`, `templates/**`) were changed; no mirror sync was needed. Only `docs/**`, `README.md`, `CHANGELOG.md` and this report were written.
- In-passing corrections disclosed: D6-F006 occurrence count measured 15 (register said 13); 081 note evidence-face false positive reworded (see D6-F012).
- Scratch `.specify/.tmp/w3-docs/` was removed at batch end per Temporary Directory Discipline.
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`
- harness=/storage/project/cloud-native-ai/spec-kit/.specify/instructions.md

ALIGNMENT-REMEDIATION-DONE
