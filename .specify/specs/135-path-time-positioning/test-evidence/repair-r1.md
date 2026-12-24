# Repair Record — repair-r1 (analyze round 1 gate repair)

- **Line**: `135-path-time-positioning` · **Run**: `r20261222T101738Z-135a` · **Stage**: `repair-r1` (analyze gate loop repair)
- **Trigger**: analyze round 1 confirmed CRITICAL/HIGH = 6 — all six verifier verdicts `confirm`, `severity_after=HIGH` (a1-F001, a1-F002, a1-F003, a3-F001, a3-F002, a3-F004); a3-F003 is validator-downgraded to LOW and does not block.
- **Scope**: six confirmed HIGH findings closed with minimal, decidable, self-consistent text repairs; a1-F004 (same-root MEDIUM on uppercase/mixed-case hex parse/resolve category) closed in the same pass as part of the a1-F003 lexical-classification repair, disclosed below. No FR/SC ids or counts changed (23 FR / 10 SC), `**Input**` commission text untouched (114 chars / UTF-8 306 bytes / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`), no code/script/template/skill/guard/compact **Input** changes, Feature 135 stays `Planned`, `Total Features` stays 128, existing historical snapshots untouched (no EAS snapshot rewrite).
- **Result**: **Findings closed 6/6** (a1-F001, a1-F002, a1-F003, a3-F001, a3-F002, a3-F004) + optional a1-F004 closed as a1-F003-adjacent consistency fix.

## 1. Findings closed (6/6)

### a1-F001 — HIGH — inconsistency (format illegal anchor classification vs FR-008 closed `unsafe-path`)
- **Closed**: chose option (a) — `unsafe-path` remains path-only; `format` classifies non-canonical/illegal anchors by the closed set into `invalid-locator` (syntax/kind/shape) and never uses `anchor-unresolvable` (no repository access).
- **Changes**:
  - `requirements.md` FR-005 (adds format illegal-anchor → `invalid-locator`, never `anchor-unresolvable`), FR-006 (format rejects non-canonical time and illegal anchor → `invalid-locator`, illegal path → `unsafe-path`), FR-007 (format description same mapping; no repo / no `anchor-unresolvable`), FR-008 (`invalid-locator` definition now includes `format` illegal anchor: unknown kind, empty value, `line` non-`[1-9][0-9]*`, `symbol` non-ASCII identifier), FR-009 (format rejection mapping), SC-002, SC-003, Edge Cases (line 235), Assumptions A-05/A-09, Clarifications Q/A 3 and 7 (mapping fixed); `format` illegal anchor in structured input remains schema-shape violation not malformed.
  - `plan.md` PA6; `research.md` R-04; `data-model.md` E-04/V-17; `contracts/grammar-and-anchors.contract.md` C-27 + traceability row; `contracts/engine-interface.contract.md` C-37 (moved `invalid canonical anchor` template under `invalid-locator`) and C-39 mapping; `tasks.md` T005/T020/T022 (format illegal anchor → `invalid-locator` exit 1, no repo access, never `anchor-unresolvable`).
- **Residual**: checklist CHK013 remains an unticked question in the dated checklist file (checklist-stage record; answered by the repaired requirements and recorded here); shared component/task red fixtures are implement-stage deliverables.

### a1-F002 — HIGH — inconsistency (content-identity-only structured input exit 1 vs 2)
- **Closed**: closed definition of `畸形结构化输入` as schema-level errors only (non-JSON, non-JSON object, unknown keys, field type errors, missing required fields, plus `format` carrying `content_identity`); explicitly named `resolve` structured input carrying only `content_identity` without temporal/path as the `invalid-locator` exit-1 named exception (not malformed, not exit 2); format-invalid content identity remains a separate exit-2 input error and does not emit a result category.
- **Changes**:
  - `requirements.md` FR-005 (named exception), FR-006 (structured form named exception), FR-008 (closed malformed definition + exception), FR-009 (exit-2 list distinguishes malformed vs format-invalid content identity vs exception), SC-003, Edge Cases (line 229), Assumptions A-05/A-08/A-09, Clarifications Q/A 7 and 9.
  - `contracts/grammar-and-anchors.contract.md` C-25 (named exception) and C-27 (non-JSON object added); `contracts/engine-interface.contract.md` C-45 (malformed closed to schema-level set, exception retained); `data-model.md` E-06/V-17; `research.md` R-04; `plan.md` PA6; `tasks.md` T020 (named exception).
- **Residual**: `tasks.md` T036 already implemented C-45's exception and closed shape list; no task-scope change needed. Checklist CHK026 stays an unticked dated question.

### a1-F003 — HIGH — underspecification (repo-less `parse` classification + parse/normalization wording)
- **Closed**: added a closed repo-less lexical classification table in FR-006 (and FR-007/FR-010): `full-commit` = exactly 40 or 64 lowercase ASCII hex (independent of target repo object format; resolve/check judge length mismatch `revision-unresolvable`), `abbreviated-commit` = lowercase hex of length ≥4 and not 40/64 (resolve/check judge `< repo full length`, ambiguity, or nonexistence `revision-unresolvable`; 41–63 hex in SHA-1 is unresolvable while SHA-256 resolves by abbreviation uniqueness), `mutable-ref` = all other accepted inputs (`HEAD`, branch, lightweight/annotated tag peeled to commit, and uppercase/mixed-case hex); normalization is explicitly owned by `resolve`/`check` (FR-010), `parse` only classifies and never normalizes; SC-002 wording changed from “解析时归一化” to parse lexically classifies / resolve-check normalize.
- **Optional a1-F004 same-root closure**: uppercase/mixed-case hex is explicitly not a commit ID class; `parse` discloses it as `mutable-ref` candidate, `resolve`/`check` resolve it only as a ref/tag/branch name (no same-name ref → `revision-unresolvable`, never as full/abbreviated commit ID), `format` rejects it as `invalid-locator`.
- **Changes**:
  - `requirements.md` FR-006 (lexical category table + format rejection), FR-007 (parse lexical classification, no normalization), FR-010 (categories, normalization by resolve/check, uppercase/mixed-case rule), SC-002, Edge Cases (line 214), Assumptions A-05/A-06/A-09, Clarifications Q/A 3/6/7/9.
  - `contracts/grammar-and-anchors.contract.md` C-19, C-20, C-26; `data-model.md` E-03, V-08; `plan.md` PA6; `research.md` R-04; `tasks.md` T005/T019/T020/T021.
- **Residual**: no engine/tests exist yet; classification is requirements/plan/contract/tasks text only (verdict evidence boundary respected). Checklist CHK020/CHK021 remain unticked dated questions.

### a3-F001 — HIGH — inconsistency (tasks `[blockedBy:]` graph missing real phase prerequisites)
- **Closed**: filled explicit `[blockedBy:]` edges so transitive closures match the narrative and TDD/phase dependencies, without reordering the 90 rows or changing task scope:
  - T004–T009 add `T001,T002,T003` (Setup flows into T010–T012 transitively).
  - T013 changes `T010` → `T010,T011` (baseline freeze enforced before owner doc edits).
  - T018 changes `T015` → `T015,T012` (US2 closure includes fact and Setup).
  - T082 changes `T075,T077,T081` → `T075,T077,T081,T017,T024,T040,T041,T045,T053` (all story verification rows and engine chain are in its closure); T083/T084 and T085–T090 inherit them transitively.
  - Recomputed: no cycles, no forward/later references; T082 closure 78, T083 82, T084 83, T085 84, T090 89; T082/T083/T084/T085 closures contain T001–T003, T010–T012, T040, T041, T045, T017, T024, T053.
  - Phase Dependencies narrative updated (Phase 2 Setup prerequisite; Phase 3 depends on T010+T011; Phase 8 T082 story-checkpoint dependencies).
  - Side-effect: MEDIUM a3-F005 (T013 before T011) is naturally closed by the T013 `blockedBy` fix.
- **Changes**: `tasks.md` T004–T009, T013, T018, T082, § Dependencies & Execution Order Phase 2/3/8.
- **Residual**: none in scope; `validate-tasks.py` PASS 0 error / 0 warning.

### a3-F002 — HIGH — inconsistency (glossary mandatory update outside EAS/Plan-Derived Coverage/SC-010 allowed-delta)
- **Closed**: kept the frozen EAS snapshot (74 members, `list_sha256 758415ad...`) and its semantics unchanged; added ONE named allowed-delta class to SC-010's single formula and T088's enumeration: **glossary term update class — exact path `.specify/glossary.md` only, for this feature's implement-wrap-up term entry (implement-wrap-up glossary protocol (FR-022)), no other term or existing file authorised**. T087 stays the owning task; Plan-Derived Coverage adds an explicit allowed-delta note (80-row count and EAS invariants unchanged); DoD-8 cross-references the named class; SC-010 Source adds `test-evidence/glossary-proposal.txt` evidence pointer.
- **Changes**:
  - `requirements.md` SC-010 ② allowed-delta formula + SC-010 Source.
  - `tasks.md` T088 allowed-delta enumeration, DoD-8, Plan-Derived Coverage allowed-delta note (T087 owning task).
  - New evidence `test-evidence/repair-r1-sc010-allowed-delta.txt` (EAS recompute 74 members / `list_sha256` matches / 0 glossary entries in snapshot / `.specify/glossary.md` tracked rc 0).
- **Residual**: no EAS snapshot or dirty-file/verbatim snapshot rewrite; docs-sync expected outcome remains “无需记录” (C-14), so no docs/ path was added to any allowed class.

### a3-F004 — HIGH — coverage gap (GATE-6 `check-ignore` record lacks `.specify/.tmp/` first-write carrier)
- **Closed**: assigned the missing record to the GATE-6 carriers:
  - T001 now records `check-ignore` verdict for the notes path (deliverable class) **and** for each first-written scratch path including `.specify/.tmp/` (expected `ignored` under `.specify/.gitignore`; verdicts in `notes/pre-change-measurements.md`).
  - T082 runs `check-ignore` before writing each `.specify/.tmp/` mutation-drill backup path and records verdicts in `mutation-drill-owner.txt` / `mutation-drill-fact.txt`.
  - T085 runs `check-ignore` before writing any first-written fixture path under `.specify/.tmp/` and records the verdict in `notes/quickstart-run.md`.
  - T088 includes the `check-ignore` verdicts for each first-written scratch/runtime path (`.specify/.tmp/` paths first written by T082/T085) in `test-evidence/scope-closure.txt` alongside the existing `classify` readings.
- **Changes**: `tasks.md` T001, T082, T085, T088 (GATE-6 itself unchanged; two carriers now literally recomputable). Tasks-only repair.
- **Residual**: none; GATE-6 check command already accepts the named carriers.

## 2. Checklist changes (factual counts only)

- `checklists/requirements-quality-2026-12-22.md`: updated the now-stale tasks line count `472 → 473` in the Specifications header line and the Notes Structural readings line (the single allowed-delta note added one line to `tasks.md`); CHK001–CHK040 items and the historical Open findings posture were left unchanged per the checklist append-only convention (`requirements.md` scanned line count remains 462; plan 534 lines; data-model 125 lines). `validate-checklist.py` re-run: status ok, 0 error / 0 warning, 104 lines / 40 items / traceable 40/40.

## 3. Plan-owned edits (all `分类=minor`; declarations in `test-evidence/repair-r1-plan-edits.txt`)

- `PLAN-EDIT: plan.md — a1-F001 format illegal anchor → invalid-locator; a1-F002 closed schema-level malformed boundary and content-identity-only named exception; a1-F003 parse repo-less lexical categories and resolve-only normalization；分类=minor`
- `PLAN-EDIT: data-model.md — a1-F001/a1-F002/a1-F003 align E-03/E-04/E-06/V-08/V-17 with format anchor classification, closed malformed boundary, parse lexical categories and resolve-only normalization；分类=minor`
- `PLAN-EDIT: contracts/grammar-and-anchors.contract.md — a1-F001 C-27/C-25 anchor classification and malformed boundary; a1-F003 C-19/C-20/C-26 repo-less lexical categories and resolve-only normalization；分类=minor`
- `PLAN-EDIT: contracts/engine-interface.contract.md — a1-F001 C-37/C-39 move invalid canonical anchor to invalid-locator templates and format rejection mapping; a1-F002 C-45 closed schema-level malformed definition；分类=minor`
- `PLAN-EDIT: research.md — a1-F001 R-04 format illegal anchor → invalid-locator; a1-F002 closed malformed boundary; a1-F003 parse lexical categories and resolve-only normalization；分类=minor`
- No substantive plan edit: no scope/architecture change, no FR/SC count change, no task decomposition or contract clause count change (62 clauses, IDs contiguous).

## 4. Evidence and gate readings

- Full gate outputs are recorded in `test-evidence/repair-r1-gates.txt`: validate-requirements 0/0; pre-analyze requirements/plan/tasks pass; validate-tasks PASS 0 error / 0 warning; validate-decision-tensions 0 error; validate-checklist ok; clause_extract 4 files 62 clauses; account-clause-coverage claimed 62 / FR 23/23 / beyond-baseline 0; audit-plan-changes `undeclared: false`; flow-class lookup `execution / - / declaration`; verbatim recompute 114 chars / 306 bytes / `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`.
- SC-010 allowed-delta amendment evidence: `test-evidence/repair-r1-sc010-allowed-delta.txt` (EAS snapshot recompute verified; historical snapshots untouched).
- Stale-count checklist update: `checklists/requirements-quality-2026-12-22.md` tasks line count 472 → 473.
- Lifecycle carriers Last Updated appended (`.specify/features/135-path-time-positioning.md`, `.specify/features.md` 135 row); Status stays `Planned`, `Total Features` stays 128.

## 5. Residuals (outside this 6-HIGH repair scope)

- Other analyze round-1 findings at MEDIUM/LOW severity were not repaired here (a1-F005…a1-F010 except the optional a1-F004 closure; a3-F003 is LOW downgrade; a3-F006…a3-F011 except a3-F005 naturally closed by the a3-F001 graph fix). They remain analyze residue for implement attention; no scope expansion was performed.
- Checklist CHK items and Open findings posture are the dated checklist-stage record and remain unticked/historical; answers live in the repaired requirements plus this repair record.
