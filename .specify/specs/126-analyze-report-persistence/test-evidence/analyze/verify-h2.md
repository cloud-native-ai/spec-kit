# verify-h2 — fresh-context independent verification of a3 HIGH findings

- line / worktree: `126-analyze-report-persistence` / `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence`
- role: fresh-context independent verifier (read-only; no artifact or code modified; this file is the only output)
- scope: the 2 HIGH findings in `.specify/specs/126-analyze-report-persistence/test-evidence/analyze/a3-findings.md` (a3-F001, a3-F002)
- authority anchors re-read on the spot (2026-12-23): `contracts/guard-and-boundary.contract.md`, `contracts/ledger-records.contract.md`, `contracts/digest-and-checker.contract.md`, `contracts/persistence-carrier.contract.md`, `contracts/owner-and-wiring.contract.md`, `tasks.md`, `plan.md`, `requirements.md`, `data-model.md`, `quickstart.md`, `.specify/templates/verification-log-template.md`, `.specify/constitution.md`, `.specify/skills/internal/analyze-artifacts/SKILL.md`, `references/detection-and-severity.md`, `.specify/shared/workflow/objective-analysis-gate.md`
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit

## Verdicts

### a3-F001: confirmed (severity HIGH)

- **original**: HIGH / category F / C-33 allowed-delta set (EAS members ∪ all files under the 126 spec dir) vs tasks.md T029 / DoD-6 / Plan-Derived-Coverage row 36 (EAS members ∪ 3 evidence-sink paths only, everything else = violation) impose mutually exclusive criteria on membership of non-EAS files under `.specify/specs/126-analyze-report-persistence/`.
- **anchor verification (re-measured this pass)**:
  - `contracts/guard-and-boundary.contract.md:16` (C-33): "**允许差异集** = `plan.md` § Expected Artifact Set 的具名成员 ∪ 路径族「126 spec 产物/证据类」（`.specify/specs/126-analyze-report-persistence/` 下全部文件）" — verified verbatim.
  - `tasks.md:260` (T029): "classify every path as Expected Artifact Set member / evidence sink class (`.specify/specs/126-analyze-report-persistence/test-evidence/`, `.specify/specs/126-analyze-report-persistence/notes/`, `.specify/specs/126-analyze-report-persistence/coverage-baseline.txt`) / violation; assert violation count = 0" — verified verbatim.
  - `tasks.md:23` (DoD-6): "范围闭合（变更集 ⊆ Expected Artifact Set ∪ 证据落点类；..." — verified.
  - `tasks.md:76` (Plan-Derived Coverage row 36): evidence-sink class enumerates the same three paths; Note "evidence sink class: not an EAS member; family included for scope audit" — verified.
  - `plan.md:194–236` (§ Expected Artifact Set): 35 member rows (lines 202–236); no row for `tasks.md`, `checklists/**`, `checkpoints/**` — verified by full read. `plan.md:239` describes the evidence-sink class as a path-family predicate under the spec dir (`test-evidence/`、`checkpoints/` 等) covered by C-33's path family and "不逐件枚举" — itself broader than tasks row 36/T029's closed three-path enumeration.
  - `requirements.md:364` (SC-009): allowed delta is described as "126 spec 产物/证据类 …" (matches C-33's broad path family).
  - `tasks.md:37` (Plan-Derived Coverage header): "证据落点类（族类一行，非第 36 成员）；本表不构成第三套成员枚举".
- **independent reasoning**:
  - Same shared object: both C-33 (authoritative contract clause, FR-023) and T029/DoD-6/row 36 (its implementing task, DoD item and coverage mapping; T029 itself carries `[green: contracts/guard-and-boundary.contract.md#C-33]`) define the permitted change set relative to feature base `3152eaa21`.
  - Change set measured on the spot: `git ls-tree --name-only 3152eaa21 -- .specify/specs/126-analyze-report-persistence/` is empty (dir absent at feature base), and `git diff --name-only 3152eaa21..HEAD -- .specify/specs/126-analyze-report-persistence/` includes `tasks.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-16.md`, `checkpoints/01-requirements.md` … `checkpoints/05-checklist.md`, plus the rest of the spec diff.
  - None of `tasks.md`, `checklists/**`, `checkpoints/**` is among the 35 EAS rows (plan.md:202–236), and none falls under the three paths T029 enumerates (`test-evidence/`, `notes/`, `coverage-baseline.txt`). Under T029's exhaustive three-way classification ("Expected Artifact Set member / evidence sink class (3 paths) / violation") each is classified `violation`; under C-33's path family (`.specify/specs/126-analyze-report-persistence/` 下全部文件) each is allowed.
  - Consequence: T029's success criterion "assert violation count = 0" is unsatisfiable on the current change set (≥8 paths would be violations before implementation starts); checking off T001…T032 necessarily modifies `tasks.md` (GATE-3 requires zero `[ ]`/`[>]` rows, tasks.md:31), so the conflict persists at implement time. DoD-6 and SC-009 closure therefore cannot be mechanically decided as written: the contract permits what the task/DoD/coverage criteria call a violation.
  - Severity calibration: per `references/detection-and-severity.md:147–157` and `objective-analysis-gate.md` rule 3, propagation surface is non-`none`, and the claim backs a DoD item (DoD-6), a verification/audit task (T029) and SC-009's containment claim → "untestable acceptance criterion" / conflicting requirement → HIGH. No downgrade.
  - Evidence note (minor, non-material): a3's line "`grep -n 'tasks\\.md' tasks.md` shows … Prerequisites:7, GATE-3:31, T006:162" — actual grep hits only `:31` and `:162` (no `:7` hit); the conclusion (tasks.md has no EAS row) is unchanged.
- **repair direction (for repair round; not applied here)**:
  - Pick one allowed-delta definition and make the rest cite it (OSOT). Consistent with C-33 + plan.md:239 + SC-009 wording "126 spec 产物/证据类": update T029's classification to `Expected Artifact Set member / .specify/specs/126-analyze-report-persistence/ allowed path family (C-33) / violation`, and update DoD-6 + row 36 to reference C-33's allowed-delta set (row 36 may keep the three paths as examples, not a closed enumeration).
  - Or, if the narrower three-path evidence-sink set is intended: narrow C-33's allowed-delta set to that enumeration and explicitly add `tasks.md`, `checklists/**`, `checkpoints/**` (as EAS members or evidence-sink entries) so the real change set is closed; align DoD-6, row 36 and T029 together, and re-run the scope audit so "violation count = 0" is decidable.

### a3-F002: confirmed (severity HIGH)

- **original**: HIGH / category C / the contract set never defines how a prior-round closed finding (`disposition: "fixed"` or `"rejected"`) is represented in round N+1, although C-11 requires every prior-round ID in the N+1 ledger, and the joint reading of C-08/C-11/C-12/C-13/C-18 yields conflicting outcomes for a previously fixed ID.
- **anchor verification (re-measured this pass)**:
  - `contracts/ledger-records.contract.md:15` (C-11): "上一轮 ledger 的每个 ID MUST 在第 N+1 轮 ledger 出现（MUST NOT 静默删除旧 ID；误报以 `rejected` + 理由保留历史）"; same clause: "同一 finding 跨轮 MUST 沿用上一轮 ID（`status` 为 `carried` 或 `residue`），MUST NOT 铸造新 ID、MUST NOT 重编号、MUST NOT 作为 New 列出" — verified verbatim.
  - `contracts/ledger-records.contract.md:12` (C-08): "`disposition`（C-10 封闭词表）、`status`（封闭集 `new`/`carried`/`residue`，表示本轮来源）" — verified.
  - `contracts/ledger-records.contract.md:14` (C-10): "`fixed` MUST 携带经 C-18 核对的 digest 条目" — verified.
  - `contracts/ledger-records.contract.md:16` (C-12): residue rows only for prior open `MEDIUM`/`LOW` in the C/H-only round — verified.
  - `contracts/ledger-records.contract.md:17` (C-13): "**Carried over** = 前后两轮均出现且本轮未获有效 `fixed` 证据的 ID；**Resolved** = 本轮 `disposition: "fixed"` 且 digest 核对为 `match` 的上一轮 ID" — verified.
  - `contracts/digest-and-checker.contract.md:11` (C-16): per-round `<spec-dir>/analyze-reports/round-<NN>/digest.json`; `entries` keyed by stable finding ID in the same ID space as the ledger.
  - `contracts/digest-and-checker.contract.md:13` (C-18): "对声明 `disposition: "fixed"` 的每个 ledger ID，检查器 MUST 要求 `digest.json` `entries` 中存在同 ID 条目：缺失 → 判 `missing-digest`（不通过、非 fixed、不构成关闭证据）" — verified.
  - `contracts/ledger-records.contract.md:19` (C-15): "新一轮 MUST NOT 销毁、覆盖或修改上一轮目录" — verified.
  - `tasks.md:150` (T003(b)): two-round fixture covers carried ID reuse/no renumber/not listed as New, new ID, C/H-only residue equality, rerun delta derivation (New / Carried over / Resolved = `fixed` + digest `match`), prior-round directory bytes unchanged — no fixture/rule for a prior-round fixed row retained into round N+1 — verified.
  - Other design artifacts re-read for a possible resolution: `requirements.md:244,246` (FR-007/FR-009), `data-model.md:37–62,170–174` (E-4/E-5/I-07/I-08), `quickstart.md:35–38` (S-2 item 4: "声明 `disposition: \"fixed\"` 的 finding 必须在同轮 `digest.json` 有同 ID 条目并满足核对的 `match` 判决"), `.specify/skills/internal/analyze-artifacts/SKILL.md:39–48` (§ Incremental re-check protocol: round record carries per-carried-finding disposition fixed/deferred/rejected with reason; no N+1 ledger/digest row representation rule). No clause defines the round-N+1 representation of a prior-round `fixed` or `rejected` row.
- **independent reasoning**:
  - C-11 requires every prior-round ID to appear in round N+1 — including IDs closed as `fixed` in an earlier round (e.g., finding open in round 1 → repaired → fixed + digest `match` in round 2 → must appear again in round 3; or fixed already in round 1 and retained in round 2).
  - `status`: not `new` (C-11/C-13), not `residue` (C-12 sanctions residue only for prior open MEDIUM/LOW in a C/H-only round) → only `carried` remains, yet no clause states that a prior closed row takes `status: "carried"`.
  - `disposition` + digest: keeping `disposition: "fixed"` triggers C-10/C-18 in the N+1 round; digest entries are per-round (C-16 path) and C-15 forbids touching prior-round directories, while no clause requires or permits copying the earlier digest entry into round N+1 `digest.json`. Without the copy, a correctly fixed finding fails the round-N+1 checker with `missing-digest` (exit 1) and C-13's formula ("本轮未获有效 `fixed` 证据") classifies it **Carried over** instead of Resolved. Switching disposition to `open`/`deferred`/`rejected` falsifies history and makes Resolved inexpressible (C-13 requires "本轮 `disposition: "fixed"` 且 digest 核对为 `match`").
  - Therefore the joint reading of C-08/C-10/C-11/C-12/C-13/C-16/C-18 is contradictory/undecidable for a previously fixed ID: every available disposition either breaks C-18/C-10 or misstates a resolved finding; the delta formula mis-buckets a retained fixed row as Carried over without a current-round digest. The `rejected` retained row also lacks an explicit status/disposition pairing (C-11 fixes disposition `rejected` + reason; C-13 would additionally count it as Carried over — overlapping a3-F003, MEDIUM).
  - Severity calibration: propagation surface is downstream normative artifacts (owner page ledger schema + checker C-18/C-20 behavior + T003(b) two-round guard fixture) — not `none`, so no MEDIUM cap applies (`references/detection-and-severity.md:147–152`, `objective-analysis-gate.md` rule 3). Conflicting normative clauses + undecidable/untestable acceptance for the round-N+1 fixture and checker verdict map to HIGH (`detection-and-severity.md:134, 154–155`). No downgrade.
- **repair direction (for repair round; not applied here)**:
  - Add one normative rule (extend C-11/C-13 and the T009 owner-page duty) fixing round-N+1 representation of prior closed findings: e.g., prior-round `fixed`/`rejected` rows retained with `status: "carried"` and unchanged `disposition`; either require round N+1 `digest.json` to carry forward entries for retained `fixed` rows (naming the authoritative round the checker verifies), or amend C-18/C-20 so retained `fixed` rows are verified against the round where the fixed evidence was declared.
  - Define the C-13 delta so already-resolved/closed IDs are not re-counted as "Carried over" (Resolved persists across later rounds); state whether a retained `rejected` row is excluded from `Carried over`.
  - Propagate the same rule to `data-model.md` E-4/E-5/I-07/I-08, `quickstart.md` S-2, T003(b) fixture assertions (include a prior-fixed row in round N+1) and the checker fixture matrix; keep the single definition point in the owner page (C-21).

## Summary

| Finding | Original severity | Verdict |
|---------|-------------------|---------|
| a3-F001 | HIGH | confirmed (HIGH) |
| a3-F002 | HIGH | confirmed (HIGH) |

- **confirmed HIGH count: 2**
- downgraded: 0
- rejected: 0
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
