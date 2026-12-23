# Repair Record — repair-r1 (analyze round 1 gate repair)

- **Line**: `134-skill-delegation` · **Run**: `r20261221T070615Z-134a` · **Stage**: `repair-r1` (analyze gate loop repair)
- **Trigger**: analyze round 1 confirmed HIGH findings — 0 CRITICAL / 7 HIGH (all verifier verdicts `confirm`, `severity_after=HIGH`)
- **Scope**: seven confirmed HIGH findings closed with minimal, decidable, self-consistent text repairs. No FR/SC ids or counts changed (34 FR / 10 SC), `**Input**` commission text untouched, no implementation/script/template/skill/guard code touched (left to implement), no scope or architecture change.
- **Result**: **Findings closed 7/7** (a1-F001, a1-F002, a1-F003, a1-F004, a2-F001, a3-F001, a3-F002)

## 1. Findings closed (7/7)

### a1-F001 — HIGH — underspecification (FR-001 / SC-010 verbatim window and persistent reference)
- **Closed**: pinned the unique comparison window and persistent canonical reference.
- **Changes**:
  - `requirements.md` FR-001: window = payload between `User description: "` prefix and final closing quote `"` on `**Input**` line (prefix/closing quote explicitly excluded); payload MUST byte-equal the persistent canonical reference: 278 Unicode chars, UTF-8 704 bytes, SHA-256 `26290ce8e07e938a55aa59f216bdda39b0c57bef9254cc61790f0e9bbf9030ad`; committed snapshot `test-evidence/verbatim-check.txt` (with recompute command); original language/punctuation/double spaces/quotes preserved.
  - `requirements.md` SC-010 ①: unified to the same single predicate/window/hash wording as FR-001.
  - `requirements.md` Edge Cases: added the verbatim window/persistent-reference case (25 Edge Cases).
  - `requirements.md` SC-010 Source: cites the persistent-reference recompute output (278 chars / UTF-8 704 bytes / SHA-256).
  - `test-evidence/verbatim-check.txt`: refreshed persistent reference snapshot with length, UTF-8 bytes, SHA-256, structural offsets, recompute command + expected output, and PASS result (`278 704 26290ce8…` verified).
  - Synced pointers: `contracts/owner-and-boundaries.contract.md` C-12 ①, `feature-ref.md` SC-010 evidence row, `tasks.md` T003/T087.
- **Residual**: the committed snapshot was extracted from the canonical `**Input**` line and is fingerprinted by the pinned length/hash; the external brief §1.1 remains a secondary comparison source when present.

### a1-F002 — HIGH — inconsistency (driver/loop target roster single authority)
- **Closed**: single machine-readable source is the minimal declaration fact `shared/declarations/facts/skill-delegation.yaml` → `driver_loop_targets` (initial only `sdd-loop-driver`); owner page carries meaning + pointer only; expansion edits the fact and syncs guards.
- **Changes**:
  - `requirements.md` FR-021, FR-025, Clarifications 452 and 454: roster declaration rewritten to point at the fact `driver_loop_targets` (owner page meaning + pointer); conflicting “由 [[STR-001]] 声明” statements removed.
  - `contracts/recursion-and-declaration.contract.md` C-30, C-34: roster single source = fact `driver_loop_targets`; owner page meaning + pointer.
  - `plan.md` Summary bullet (recursion/anti-nesting), `research.md` R-02 item 3, `tasks.md` T034 + DoD-5: aligned to same fact/pointer wording.
  - Note: A-08 as read contains no roster-declaration sentence (per a1-F002 verdict's evidence boundary); A-08 left unchanged.
- **Residual**: none; [[STR-001]] remains the concept owner for meaning/pointer, not a second roster value list.

### a1-F003 — HIGH — inconsistency (FR-032 editable owners vs read-only pointer owners)
- **Closed**: FR-032 split into two explicit lists aligned with Clarifications 2026-12-21 FR-032 landing list (Clarification 453) and A-12:
  - **Editable list (minimal edits)**: `subagent-definitions.md` (A-08 additive boundary only), `skills/internal/run-agent/SKILL.md`, `framework-map.md`, `templates/skills.md` / `.specify/skills.md` / `.specify/templates/skills.md`, `docs/reference/skills/specification.md`, `templates/skills-template.md`, `scripts/bash/create-new-skill.sh`, `create-skills/SKILL.md` (+ its quality checklist), `improve-skills/SKILL.md`, `run-skills/SKILL.md`, and the 8 A-11 skill declarations.
  - **Read-only pointer-reference list (MUST NOT rewrite)**: `superagent-definitions.md`, `skill-reference-definitions.md`, `surface-interface-definitions.md`, `stateful-skill-definitions.md`, `agent-definitions.md`, `feedback-step.md`, `artifact-commit-step.md`, `stage-prompts.md`; 131 owner remains explicitly untouched.
- **Changes**: `requirements.md` FR-032; `plan.md` Summary bullet aligned to the same read-only/editable split (C-05/C-07/C-08/C-46/C-48). C-05 already enumerated the read-only owners; no edit needed.
- **Residual**: none.

### a1-F004 — HIGH — underspecification (SC-010 containment not mechanically recomputable)
- **Closed**: four gaps pinned:
  1. **Fixed allowed set**: committed EAS snapshot `test-evidence/eas-snapshot-896b3f05d.txt` — 69 members extracted from `plan.md` § Expected Artifact Set at plan commit `896b3f05d`, `list_sha256: 269f456ec8fcc188b615e6a347cdb34673d8984649502a8fef2bed62dfa6dcb0` (recompute verified); does not drift with later plan edits. Registration carriers `.specify/features/134-skill-delegation.md` and `.specify/features.md` are already members (lifecycle-target).
  2. **Worktree-inclusive comparison command**: `git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6` (base commit vs working tree, includes staged/unstaged tracked changes) ∪ `git ls-files --others --exclude-standard`.
  3. **Frozen dirty-file baseline**: committed `test-evidence/dirty-file-baseline.txt` recording the pre-existing main-repo dirty file `.specify/trigger/index.json` (` M`, working SHA-256 `bb7ed0e3…`, HEAD blob SHA-256 `2839f334…`), clean line-worktree baseline at feature start, closure comparison method, and decidable no-push check (no upstream branch config; no remote ref for `134-skill-delegation`).
  4. **Explicit stage enumeration**: allowed set single formula = EAS snapshot members ∪ spec-subtree evidence class ∪ stage wrap-up record class, with stages enumerated (`requirements / clarify / plan / tasks / checklist / analyze / implement / review`); undefined “本阶段” removed.
- **Changes**: `requirements.md` SC-010 (②③④) + SC-010 Source + A-14; `contracts/owner-and-boundaries.contract.md` C-12; `contracts/postprocessing-and-delivery.contract.md` C-58; `plan.md` lines 88/92/565; `data-model.md` I-14; `feature-ref.md` SC-010 row (L116) + §8 (L137); `tasks.md` T085/T086/T087 + Notes baseline pointer.
- **Residual**: baseline and push checks are local/read-only (no network); closure verification against the snapshot and baseline is left to implement (T085/T086).

### a2-F001 — HIGH — inconsistency (three mutually different scope-closure formulas)
- **Closed**: single formula owner = `requirements.md` SC-010: `变更集 ⊆ EAS ∪ 规格子树证据类 ∪ wrap-up 记录类` (EAS members fixed by committed snapshot `test-evidence/eas-snapshot-896b3f05d.txt`; lifecycle registration carriers already carried by EAS lifecycle-target members). Other statements converted to pointers to SC-010 rather than restating a divergent formula.
- **Changes**:
  - `data-model.md` I-14 (L192): points to SC-010 single formula/snapshot.
  - `plan.md` Constitution Check XXVI (L88) and Re-check ⑤ (L92): point to SC-010 allowed set + snapshot.
  - `feature-ref.md` §8 review rule (L137): points to SC-010 allowed set.
  - Contracts C-12/C-58: projections point to SC-010 as owner (scope commands/baselines aligned with a1-F004).
- **Residual**: none; no scope/architecture change (all edits `分类=minor`).

### a3-F001 — HIGH — inconsistency (C-40 25 verbs vs T046 24)
- **Closed**: `tasks.md` T046 changed from `24-member closed list per C-40` to `25-member closed list per C-40`. C-40 remains the value owner and was not altered (25 tokens recomputed by verifier: 19 English + 6 Chinese). No other 24/25-member references found.
- **Changes**: `tasks.md` T046 (L324).
- **Residual**: none.

### a3-F002 — HIGH — inconsistency (shipped pointer path convention)
- **Closed**: shipped owner-doc pointers unified to install-state path `.specify/shared/definitions/skill-delegation-definitions.md`.
- **Changes**:
  - `contracts/postprocessing-and-delivery.contract.md` C-46: template/scaffold pointer path changed to install-state path; C-48: access-surface skill pointer uses install-state path; C-55: surfaces guard expectation mentions install-state path.
  - `tasks.md` T050 (L328): template pointer path + scaffold same install-state-path pointer; T060 (L344): create-skills pointer install-state path; T006 (L229): guard expectation includes shipped template/scaffold/guide/integration pointers; DoD-4: install-state pointer; T087: install-state pointer checks.
  - `research.md` R-09: template comment pointer + scaffold header pointer use install-state path.
  - `plan.md` Fact Impact Sweep coincidental hit reason updated for install-state path.
  - `tasks.md` T041 and C-08 already used install-state path (verified, unchanged).
- **Residual**: `scripts/` is also rewritten by install-time `rewrite_paths`, but the convention is unified to install-state path per finding and Constitution XIX/XXI path convention.

## 2. Checklist changes (factual counts only)

- `checklists/requirements-quality-2026-12-21.md`: updated now-stale mechanical counts — requirements scanned lines `464 → 465` (header + Notes checker run), `Edge Cases=24 → 25` (header + Structural readings). CHK001–CHK040 items left unchanged (unticked questions; no CHK text asserted a false fact).
- `checklists/requirements.md` (requirements-stage historical checklist): updated line 18 SC-010 containment summary (old formula/command) and line 22 Edge Cases count `24 → 25` (+ new case). Dated historical gate-run log line 37 left unchanged as a dated reading.
- `validate-checklist.py` on `checklists/requirements-quality-2026-12-21.md` re-run after edits: status=ok, 0 errors / 0 warnings, 104 lines / 40 items / traceable 40.

## 3. Plan-owned edits (all `分类=minor`; declarations in `test-evidence/repair-r1-plan-edits.txt`)

- `PLAN-EDIT: plan.md — a2-F001 converge scope-closure formula to SC-010 single owner; a1-F003 align owner editable/read-only split; a1-F002 roster single-source pointer；分类=minor`
- `PLAN-EDIT: data-model.md — a2-F001 I-14 scope-closure formula points to SC-010 single owner；分类=minor`
- `PLAN-EDIT: feature-ref.md — a2-F001 §8 review rule points to SC-010; a1-F001/F004 SC-010 evidence pointers；分类=minor`
- `PLAN-EDIT: contracts/owner-and-boundaries.contract.md — a1-F001/F004 C-12 unique verbatim predicate, EAS snapshot, worktree-inclusive command, dirty baseline；分类=minor`
- `PLAN-EDIT: contracts/recursion-and-declaration.contract.md — a1-F002 C-30/C-34 roster single source in fact driver_loop_targets；分类=minor`
- `PLAN-EDIT: contracts/postprocessing-and-delivery.contract.md — a2-F001 C-58 scope-closure pointer to SC-010; a3-F002 C-46/C-48/C-55 install-state pointer path；分类=minor`
- `PLAN-EDIT: research.md — a1-F002 R-02 roster single source in fact; a3-F002 R-09 install-state pointer path；分类=minor`
- No substantive plan edit: no scope, architecture, FR/SC semantics/count, or task decomposition change.

## 4. Evidence and gate readings

- Persistent verbatim reference: `test-evidence/verbatim-check.txt` (278 chars / UTF-8 704 bytes / SHA-256 `26290ce8…`; recompute command + PASS).
- EAS snapshot: `test-evidence/eas-snapshot-896b3f05d.txt` (69 members; `list_sha256: 269f456e…`, recompute verified).
- Dirty-file baseline: `test-evidence/dirty-file-baseline.txt`.
- Plan-edit declarations: `test-evidence/repair-r1-plan-edits.txt`.
- Full gate outputs recorded in `test-evidence/repair-r1-gates.txt` (validate-requirements 0/0; pre-analyze requirements/plan/tasks pass; validate-tasks PASS 0 error; validate-decision-tensions 0 error; audit-plan-changes undeclared=false; validate-checklist ok; flow-class execution/-/declaration).

## 5. Residuals (outside this 7-HIGH repair scope)

- Other analyze round-1 findings at MEDIUM/LOW severity were not modified here (e.g. a1-F005 SC-010 delegation-reuse carrier invariant wording, a1-F006 Q-02 disposition, a2-F002 T-003 evidence count, etc.); they remain for subsequent analyze rounds. No scope expansion was performed.
- Checklist historical Open findings posture section was left as the checklist-stage record; only factual current-count assertions were updated.
