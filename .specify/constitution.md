<!--
Sync Impact Report
- Version change: 1.22.0 → 1.23.0 (MINOR; new Principle XXVI added, 2026-12-14)
- Added principles: XXVI. Gitignore Discipline (忽略纪律) — the project's `.gitignore` and its
  patterns are the authoritative carrier of what MUST NOT enter version control; the principle
  carries the authority, hard prohibition, two checkpoints and pointer to the single owner page
- Source pointers: owner page `.specify/shared/guidelines/gitignore-discipline.md`
  (framework source `shared/guidelines/gitignore-discipline.md`, byte-identical via sync-mirrors.py)
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XXV. Gitignore Discipline (忽略纪律); principles 24 → 25
  ✅ .specify/templates/constitution-template.md — runtime mirror re-projected via sync-mirrors.py
  ✅ templates/instructions-template.md + .specify/instructions.md — new `## Gitignore Discipline (忽略纪律)` section
  ✅ skills/internal/manage-constitution/SKILL.md — MUST-include list 17 → 18 entries
  ✅ .specify/skills/internal/manage-constitution/SKILL.md — runtime mirror re-projected via sync-mirrors.py
  ⚠️ tests/contract/test_constitution_double_landing.py — count pins 25 / 26 / 18, watchlist 12 (same trip)
  ⚠️ tests/contract/test_fast_fail_discipline.py — version 1.23.0, rows 26/25, watchlist 12, sections 43/44 (same trip)
- Follow-up TODOs: none
- Preserved by design: pointer-only to its owner page; adds no linter, scorer, registry or workflow step
-->

<!--
Sync Impact Report
- Version change: 1.21.0 → 1.22.0 (MINOR; new Principle XXV added, 2026-12-10)
- Added principles: XXV. Commission Fidelity (委托保真) — every flow that restates a user commission before acting (thinking summary, task brief, dispatch payload, translated prompt) MUST preserve the commission's semantics across every restatement and every language hop; the original text and its language are canonical, every restatement carries a fidelity ledger, the four load-bearing classes are each explicitly carried or disposed of, back-translation is checked before acting, and both hops obey one discipline; the full discipline has exactly one owner page and is referenced by path, not restated
- Source pointers (handoff contract C-28 / FR-028): draft `.specify/specs/123-commission-fidelity/requirements.md` § 待落位原则草案; owner `shared/definitions/commission-fidelity-definitions.md` (+ runtime mirror `.specify/shared/definitions/commission-fidelity-definitions.md`, byte-identical)
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XXIV. Commission Fidelity (委托保真); principles 23 → 24
  ✅ .specify/templates/constitution-template.md — runtime mirror re-projected via sync-mirrors.py (byte-identical)
  ✅ skills/internal/manage-constitution/SKILL.md — MUST-include list 16 → 17 entries
  ✅ .specify/skills/internal/manage-constitution/SKILL.md — runtime mirror re-projected via sync-mirrors.py (byte-identical)
  ✅ templates/plan-template.md — verified untouched: the Constitution Check roster renders dynamically from `.specify/constitution.md`
  ✅ templates/requirements-template.md / templates/tasks-template.md / README.md / docs/tutorials/quickstart.md — verified to carry no principle-number or version reference this amendment changes
  ⚠️ tests/contract/test_constitution_double_landing.py — count pins (template 23 / live 24 / skill 16, watchlist 11) are NOT updated by this run (explicit scope constraint: tests untouched); expected readings after the follow-up: 24 / 25 / 17, watchlist 12
  ⚠️ tests/contract/test_fast_fail_discipline.py — live version pin 1.21.0 is NOT updated by this run for the same reason; C-5 reads red until the follow-up sets 1.22.0
- Follow-up TODOs: (a) guard-pin follow-up in one batch — the double-landing triple plus watchlist plus the fast-fail version pin; (b) the owner doc references the principle by name only, so no write-back is needed; the 123 spec is a dated design source and is not rewritten (C-28 item 3)
- Preserved by design: version stays in the project's recorded 3-segment form (the upstream `x.y.z.ddd` daily counter is a recorded divergence, guarded by test_x7); the template roster numeral is XXIV while the live roster numeral is XXV — per-surface numbering is normal per `contracts/governance-landing.contract.md#C-25`; the principle is pointer-only to its owner page and adds no linter, scorer, registry or workflow step
-->

<!--
Sync Impact Report
- Version change: 1.20.0 → 1.21.0 (MINOR; new Principle XXIV added, 2026-11-28)
- Added principles: XXIV. Surface Interface Classification (表面接口分类) — every command and skill is a surface with exactly one declared facing; human-facing surfaces answer their default invocation in natural language, machine-facing surfaces expose a programmatic contract and are never registered as human entries; the principle, closed vocabulary and both contracts have one owner page and are referenced, not restated
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XXIII. Surface Interface Classification; principles 22 → 23
  ✅ skills/internal/manage-constitution/SKILL.md (+ .specify/skills mirror) — MUST-include list 15 → 16 entries
  ✅ templates/instructions-template.md + .specify/instructions.md — one ambient `## Surface Interface Classification (表面接口分类)` pointer section
  ✅ shared/definitions/surface-interface-definitions.md (+ .specify mirror) — NEW owner page (landed in batch B0)
  ✅ shared/definitions/script-interface-definitions.md — §1.5 provenance test becomes the distribution-layer path alone (recorded substitution, Feature 113)
  ✅ tests/contract/test_constitution_double_landing.py — template 23 / live 24 / skill 16; watchlist 10 → 11
  ✅ tests/contract/test_fast_fail_discipline.py — live version pin 1.20.0 → 1.21.0; watchlist 10 → 11
- Follow-up TODOs: none
- Preserved by design: the owner page carries every rule; the constitution and instructions carry pointers only. The live roster numeral is XXIV while the template roster numeral is XXIII — per-surface numbering is normal per `contracts/governance-landing.contract.md#C-25`
-->

<!--
Sync Impact Report
- Version change: 1.19.2 → 1.20.0 (MINOR; new Principle XXIII added, 2026-11-12)
- Added principles: XXIII. AI-Generated Code Review Policy — human-written changes are reviewed by humans through the git-branch-based review flow; AI-written changes are reviewed by AI through a direct merge to the declared trunk followed by an AI review of the merged git history; authorship decides the review flow and any instructions-level policy MUST point to this principle
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XXII. AI-Generated Code Review Policy; principles 21 → 22
  ✅ skills/internal/manage-constitution/SKILL.md (+ .specify/skills mirror) — MUST-include list 14 → 15 entries
  ✅ tests/contract/test_constitution_double_landing.py — template 22 / live 23 / skill 15; watchlist 9 → 10
  ✅ tests/contract/test_fast_fail_discipline.py — live version pin 1.19.2 → 1.20.0; gate rows 22 → 23 (before-state 21 → 22); watchlist 9 → 10; the stale `.specify/memory/constitution.md` literal repaired to `.specify/constitution.md` so the live-facing checks actually run
- Follow-up TODOs: (a) the routing engine returned `sdd` (`sdd-traceability-required`) for this amendment; the direct amendment is an explicit user-directed deviation from the SDD flow, logged here per the Dogfooding deviation-logging rule; (b) the live roster carries this principle as XXIII while the template roster carries it as XXII — per-surface numbering is normal per `contracts/governance-landing.contract.md#C-25`
- Preserved by design: the policy names the git workflow declaration as the owner of branch and trunk facts, and adds no second review ledger, approval gate or tracking surface
-->

<!--
Sync Impact Report
- Version change: 1.19.1 → 1.19.2 (PATCH; lifecycle narrative convergence, 2026-11-10)
- Modified principles: None (no principle text changes)
- Modified sections: Feature Governance → Feature Lifecycle Management — `Sealed` is added as the terminal status for new work, and `Completed` is marked legacy-only (closed for new work; no retroactive rewrite, no downgrade). The value domain and the `Ready for Review → Sealed` transition stay owned by `shared/workflow/acceptance-hardening.md` § Feature Status; this narrative converges to that owner and restates no transition rule (Feature 099 T014, FR-003 / C-027)
- Added principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — verified to carry no lifecycle or terminal-state narrative (generic `[SECTION_2_NAME]` / `[SECTION_3_NAME]` placeholders only), so there is no terminal-state wording there to converge; unchanged
  ✅ tests/contract/test_fast_fail_discipline.py — live version pin 1.19.1 → 1.19.2 (the file's own live-path literal is baseline-red for an unrelated path reason; the expectation literal follows the amendment)
  ✅ tests/contract/test_script_interface_contract.py — C-25's oracle repaired: the 089 Sync Impact Report block is located by its own version change instead of a fixed 40-line window (same repair the C-12 guard already records for the 051 block), then required to name the 089 principle as before
- Follow-up TODOs: none
- Preserved by design: the schema owner decides the value domain; a constitution narrative bullet is a projection, never a second enumeration — it names the owner and adds no threshold, transition table or value-domain copy
-->

<!--
Sync Impact Report
- Version change: 1.19.0 → 1.19.1 (PATCH; carrier correction, 2026-11-10)
- Modified principles: VII. Workflow Gates — the Pre-Status-Flip Gate's status-line carrier is corrected from `verification.log` to `verification.md`: the framework's implementation chain (acceptance-hardening § Gates, the implement template, the closure checker) reads `verification.md`, and the repository ignores `*.log`, so the previous literal named a file the chain never reads. User ruling (2026-11-10): amend the constitution to the framework carrier rather than create a second record surface.
- Added principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ shared/guidelines/better-harness.md (+ .specify mirror) — the two sensor references now name verification.md
  ✅ tests/contract/test_fast_fail_discipline.py — live version pin 1.19.0 → 1.19.1
- Follow-up TODOs: none
-->

<!--
Sync Impact Report
- Version change: 1.18.0 → 1.19.0 (MINOR; new Principle XXII added, 2026-11-09)
- Added principles: XXII. Re-Anchoring (不忘初心 · 温故而知新) — every agent persists a task ANCHOR and a RULE anchor, and after every core step runs compact -> reload -> evaluate at T0/T1/T2, with the five direction questions asking the RULES first and yielding `on-track` / `correction-applied` / `decision-needed`; only `decision-needed` is surfaced, never an approval request
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XXI. Re-Anchoring; principles 20 → 21 (Feature 090)
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 13 → 14 entries (Feature 090)
  ✅ templates/instructions-template.md + .specify/instructions.md — one ambient `## Re-Anchoring (不忘初心 · 温故而知新)` section (Feature 090)
  ✅ shared/definitions/re-anchoring-definitions.md (+ .specify mirror) — NEW owner: the two concepts, T0/T1/T2 tiers, the agent obligation and its boundaries (Feature 090)
  ✅ shared/definitions/agent-definitions.md — `## Re-Anchoring Obligation` section (Feature 090)
  ✅ skills/external/sdd-loop-driver/references/checkpoint-protocol.md — § Direction audit rewritten rule-first (Feature 090)
  ✅ tests/contract/test_constitution_double_landing.py — template 21 / live 22 / skill 14; watchlist 8 → 9 (Feature 090)
  ✅ tests/contract/test_fast_fail_discipline.py — version pin, three count pins, watchlist length, section-count pins (Feature 090)
- Follow-up TODOs: (a) Feature 090's SDD chain (clarify / plan / tasks / review) is still to be run on top of this pre-landed implementation; (b) the template roster carries this principle as XXI while this live roster carries it as XXII — per-surface numbering is normal per `contracts/governance-landing.contract.md#C-25`
- Preserved by design: the owner is `shared/definitions/`, so no new guideline implementation surface is introduced; this principle adds a reviewing habit, not machinery
-->

<!--
Sync Impact Report
- Version change: 1.17.0 → 1.18.0 (MINOR; new Principle XXI added, 2026-11-09)
- Added principles: XXI. Script Interface Contract (Declared, Zero-Side-Effect) — every functional, non-read-only script MUST answer `-h`/`--help` and `--version` before doing anything, and MUST reject an undeclared option non-zero; a file that acts when run directly is in scope whatever else also sources or imports it; pytest modules, pure libraries and read-only scripts are outside the REQUIRED set; the rule binds framework, downstream and third-party functional scripts alike and is pointer-only to `shared/definitions/script-interface-definitions.md`
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XX. Script Interface Contract; principles 19 → 20 (Feature 089 T020)
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 12 → 13 entries (Feature 089 T021)
  ✅ templates/instructions-template.md + .specify/instructions.md — one ambient `## Script Interface Contract` section (Feature 089 T022/T024)
  ✅ .specify/templates/constitution-template.md + .specify/skills/internal/manage-constitution/SKILL.md — mirrors re-projected (Feature 089 T025)
  ✅ tests/contract/test_constitution_double_landing.py — template 20 / live 21 / skill 13; watchlist 7 → 8 (Feature 089 T017)
  ✅ tests/contract/test_fast_fail_discipline.py — instruction section-count pins shifted by one for the new ambient section (Feature 089 T026)
- Follow-up TODOs: none
- Preserved by design: the template roster carries this principle as XX while this live roster carries it as XXI — per-surface numbering is the shape `contracts/governance-landing.contract.md#C-25` already states as normal; the rule's detail is owned by `shared/definitions/script-interface-definitions.md` (+ its `.specify` mirror), so no new guideline file is introduced; the gate scanner's patterns are NOT widened
-->

<!--
Sync Impact Report
- Version change: 1.16.0 → 1.17.0 (MINOR; new Principle XX added, 2026-11-06)
- Added principles: XX. Efficient Test Execution (Concurrent by Default) — test coverage is necessary and never sufficient, so the cost of running a suite is a quality attribute at the same tier as coverage; the criterion that decides whether efficiency is releasable, the choice between process-level parallelism, asynchronous concurrency and neither, the isolation preconditions that make parallel execution legitimate, and the ways of being faster that are never admissible are all owned by `shared/guidelines/test-execution-efficiency.md` and referenced, not restated; the principle governs what tests cost to execute while the pre-existing test-quality principles govern what test exists and when it is written
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XIX. Efficient Test Execution (Concurrent by Default); principles 18 → 19 (Feature 086 T021)
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 11 → 12 entries (Feature 086 T026)
  ✅ .specify/skills/internal/manage-constitution/SKILL.md + .specify/templates/*.md — mirrors byte-identical (Feature 086 T027)
  ✅ templates/instructions-template.md (+ .specify/instructions.md, generated) — new ambient `## Test Execution Efficiency (测试执行效率)` section after `## Single-Run Evidence Discipline`; top-level sections 32 → 33 (template) / 33 → 34 (live) (Feature 086 T024, T025)
  ✅ shared/guidelines/test-execution-efficiency.md (+ .specify mirror) — NEW owner of the full discipline: the coverage-insufficiency argument, the criterion for efficiency as a quality attribute, the parallelism / async / neither decision table with its discriminating property, the isolation preconditions, the four measurement anchors, the inadmissible shortcuts, and the boundary with the test-quality principles (Feature 086 T020)
  ✅ tests/contract/test_constitution_double_landing.py — template 19 / live 20 / skill 12; watchlist 6 → 7 (Feature 086 T028)
  ✅ tests/contract/test_fast_fail_discipline.py — version pin, three count pins, watchlist length, section-count pins (Feature 086 T028)
  ⚠️ tests/contract/test_test_execution_efficiency.py (NEW) — the six-surface both-sides guard with a red leg per surface (Feature 086 T011); pending, see Follow-up TODO (b)
- Follow-up TODOs: (a) the template roster carries this principle as XIX while this live roster carries it as XX — the per-surface numbering `contracts/principle-landing.contract.md` § C-025 already states as normal, not a new divergence; (b) the six-surface guard `tests/contract/test_test_execution_efficiency.py` is authored by Feature 086 T011 in the same feature; this block records it as pending until that guard is claimed green at T031, and the entry is not evidence that the guard already passes
- Preserved by design: `templates/plan-template.md` renders the principle roster dynamically, so the new row needs no edit; this principle is worded to add zero blocking hits to `scan-confirmation-gates.py` — the scanner's patterns are NOT widened; the owner is a `shared/guidelines/` document, so no new command, skill entry template or runtime service is introduced
-->

<!--
Sync Impact Report
- Version change: 1.15.0 → 1.16.0 (MINOR; new Principle XIX added, 2026-11-05)
- Added principles: XIX. Self-Explanatory Structure (不言自明) — names, paths and structures MUST carry the information their user needs, judged from the user's view rather than from implementation-internal clarity; the ceiling is direct visibility and the floor is one simple command (a satisfied floor is enough to support a change); the principle MUST NOT justify preventive redesign, each optimization task raises at most one information dimension and lands it through a reconcile mechanism, and an encoded attribute keeps its original source of truth with names and paths as projections of it
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XVIII. Self-Explanatory Structure; principles 17 → 18 (Feature 082 T011)
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 10 → 11 entries (Feature 082 T013)
  ✅ .specify/skills/internal/manage-constitution/SKILL.md + .specify/templates/constitution-template.md — mirrors byte-identical (Feature 082 T014)
  ✅ shared/definitions/self-explanatory-definitions.md (+ .specify mirror) — NEW owner of the full definition: concept, user-view reachability, scope, relation to sibling principles, authority, encoded-attribute source of truth, and dimension-addition order
  ✅ tests/contract/test_constitution_double_landing.py — template 18 / live 19 / skill 11; watchlist 5 → 6
  ✅ tests/contract/test_self_explanatory_constitution.py (NEW) — C-1…C-8 plus the C-20/C-21 reference-not-copy clauses
- Follow-up TODOs: (a) `tests/contract/test_fast_fail_discipline.py::test_x13_double_landing_three_count_pins` and `::test_x15_watchlist_gains_principle_title` re-pin the carrier's three counts (17/18/10) and watchlist length (5) at import time; they are raised in the same change that lands this amendment's count update — a guard pin, not a second source of the values; (b) the template roster carries XVIII while this live roster carries XIX, which is the per-surface numbering C-3 of `contracts/constitution-double-landing.contract.md` already states as normal, not a new divergence
- Preserved by design: `templates/plan-template.md` renders the principle roster dynamically, so the new row needs no edit; no new `shared/guidelines/` file is introduced (the owner is a `shared/definitions/` document); the gate scanner's patterns are NOT widened — the principle block was written to produce zero new blocking hits
-->

<!--
Sync Impact Report
- Version change: 1.14.0 → 1.15.0 (MINOR; new Principle XVIII added, 2026-10-27)
- Added principles: XVIII. Grounded Naming — a name links an entity into the project's knowledge network and MUST NOT be improvised; the first available source decides, in order: user instruction > project convention > imitation of the closest same-kind siblings > a self-chosen descriptive name; a mandated rename lands in every reference in the same change
- Modified principles: VI. Continuous Quality & Observability — two bullets added: symptom suppression is not a fix (judge success at the whole-run level), and version control is the backup (no `.bak` / `.backup` / `.orig` copies)
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — X. Non-Destructive Remediation gains the two new bullets; new XVII. Grounded Naming; principles 16 → 17
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 9 → 10 entries
  ✅ templates/instructions-template.md (+ mirror + .specify/instructions.md) — two ambient sections: `## Root-Cause Problem Solving` and `## Grounded Naming`
  ✅ tests/contract/test_constitution_double_landing.py — template 17 / live 18 / skill 10; watchlist 4 → 5
  ✅ tests/contract/test_fast_fail_discipline.py — version 1.15.0, counts, watchlist length, rendered rows, and the stale section-count pins
- Follow-up TODOs: none
- Preserved by design: `templates/plan-template.md` renders the principle roster dynamically, so the new row needs no edit; the rules are short enough to live in the constitution itself, so no new `shared/` guideline is introduced; the live roster keeps its own numbering (Grounded Naming is XVIII here, XVII in the template)
-->

<!--
Sync Impact Report
- Version change: 1.13.0 → 1.14.0 (MINOR; new Principle XVII added, 2026-10-27)
- Added principles: XVII. Directory Governance (Named, Documented, Ignored When Temporary) — every directory MUST exist for a documented reason, under a documented lowercase kebab-case name, and be registered in its area's directory map in the same change that creates it; a temporary directory MUST use a sanctioned root and be matched by `.gitignore` before its first write
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XVI. Directory Governance; principles 15 → 16
  ✅ skills/internal/manage-constitution/SKILL.md — `MUST include` list 8 → 9 entries
  ✅ shared/guidelines/directory-governance.md (+ .specify mirror) — NEW owner: naming rules, registration obligation, area-owner index, temporary-directory routing
  ✅ templates/instructions-template.md (+ mirror + .specify/instructions.md) — the `## Temporary Directory Discipline` section gains the directory-governance pointer; section count unchanged
  ✅ tests/contract/test_constitution_double_landing.py — counts raised (template 16 / live 17 / skill 9); watchlist 3 → 4
  ✅ tests/contract/test_fast_fail_discipline.py — stale pins raised in the same batch (version 1.14.0, counts, watchlist length)
  ✅ tests/contract/test_directory_governance.py (NEW) — guards owner declaration, naming/registration rules, temp-dir routing, and the ambient pointer
- Follow-up TODOs: (a) a repo-root `tmp/` directory (git-ignored, holds `eval-baseline/`) predates this principle and is not a sanctioned root — relocating it vs. registering it is a user decision, so it is left untouched; (b) the template carries XV. Single-Run Evidence while the live roster does not — an independent downstream numbering choice, not caused by this amendment
- Preserved by design: `templates/plan-template.md` is untouched (it enumerates principles dynamically); requirements/tasks templates carry no principle-number reference this amendment changes; `scripts/` and `src/specify_cli/` are untouched
-->

<!--
Sync Impact Report
- Version change: 1.12.0 → 1.13.0 (MINOR; new Principle XVI added, 2026-09-23)
- Added principles: XVI. Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) — an anomaly found mid-run MUST be triaged before it is acted on, by one binary and decidable question: does resolving it need correction (exactly one reading consistent with the recorded intent, local and reversible, no downstream premise falsified, blast radius inside the declared scope) or decision (a choice between readings, or intent no artifact records)? Correction is repaired in passing and disclosed at wrap-up; decision halts at the anomaly point and hands the user a surface report
- Modified principles: None
- Removed sections: None
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XIV. Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest); principles 13 → 14
  ✅ templates/commands/constitution.md — `MUST include` list 7 → 8 entries; the four per-tool copy trees regenerated by regen-command-copies.py
  ✅ shared/guidelines/fast-fail.md (+ .specify mirror) — NEW discipline authority: the binary triage criterion and its mechanical test, the two closed lists with a fixed entry syntax, the surface-report form and its closed disposition set, the bidirectional growth rule, five boundary declarations, and the owner literal of the subagent dispatch-injection clause
  ✅ templates/instructions-template.md (+ mirror + .specify/instructions.md) — new ambient `## Fast Fail Discipline` summary+pointer section between User-Facing Comprehension and Dogfooding Practice; top-level sections 18 → 19 (template) / 19 → 20 (live)
  ✅ 8 pre-existing scattered instance points converged to one pointer line each, their behaviour text verbatim unchanged
  ✅ tests/contract/test_fast_fail_discipline.py (NEW; 105 functions mapped one-to-one onto contract clauses) + test_constitution_double_landing.py (four pins raised in the same batch) + test_user_facing_comprehension_doc.py (interface class ⑪ rule sources gain this discipline; dedup pin 8 → 9)
- Follow-up TODOs: (a) `scan-confirmation-gates.py --baseline` reads a TOP-LEVEL `total` key while the frozen baseline nests it under `confirmationGates`, and its exit code reflects only violations — so it cannot serve as an equality gate (proved by mutation drill: doctored frozen total 99 still exits 0); (b) `generate-instructions.sh` reconciles only WHOLE sections, so a bullet added inside an existing section never reaches already-initialized projects — the `Inherited premises` bullet at `templates/instructions-template.md:41` is absent from this live file while 10 files point readers at it; (c) an over-broad count pattern yielding a FALSE RED is in neither closed list and was settled by doubtful-strict alone in two independent reviews — a growth-loop candidate whose evidence qualification (2 independent observations) is already met
- Preserved by design: `templates/plan-template.md` is untouched — it enumerates constitution principles dynamically, so this principle enters every downstream plan gate with zero edit (rendered rows 15 → 16); `scripts/` and `src/specify_cli/` are untouched, including the gate scanner's `POLICY_DOCS` / `SELF_REL` / `BLOCKING_PATTERNS`, because gate neutrality is achieved by wording (design avoidance) and NOT by widening the exemption set

Previous change (1.11.0 → 1.12.0, MINOR): Principle XV User-Facing Comprehension (No Jargon, With Context) added — every message a flow sends to a human must be readable by someone who did not take part in the run, bounding both its vocabulary and the context it carries; discipline anchored at `shared/guidelines/user-facing-comprehension.md`. That amendment's own Sync Impact Report block is preserved VERBATIM below this one, together with its still-open Follow-up TODOs and its frozen-by-SHA `confirmation-gates.md` preservation note.
-->

<!--
Sync Impact Report
- Version change: 1.11.0 → 1.12.0 (MINOR; new Principle XV added, 2026-09-18)
- Added principles: XV. User-Facing Comprehension (No Jargon, With Context) — every message a flow sends to a human must be readable by someone who did not take part in the run, which bounds both its vocabulary (closed whitelist / blacklist) and the context it carries (floor + ceiling with an adjudication order), judged by reproducible criteria rather than taste
- Modified principles: None
- Removed sections: None
- Backflow repaired by this amendment: Principle XIV (One Source of Truth) had reached THIS file but was never added to `templates/constitution-template.md`, so no downstream project ever received it — `grep -c "One Source"` returned 0 in both templates. It now lands as template Principle XII, and the pair is guarded by `tests/contract/test_constitution_double_landing.py` (a named watchlist asserted on both sides by set membership, plus a mutation probe proving the guard fails when either side loses a title). That accident is the guard's first tested sample.
- Templates requiring updates:
  ✅ templates/constitution-template.md — new XII. One Source of Truth (Authority & Reference Discipline) + XIII. User-Facing Comprehension (No Jargon, With Context); principles 11 → 13
  ✅ templates/commands/constitution.md — `MUST include` list 5 → 7 entries, each with an anchor sub-bullet (referenced, not restated) and a no-new-machinery sub-bullet; 4 per-tool copy trees regenerated
  ✅ shared/guidelines/user-facing-comprehension.md (+ .specify mirror) — NEW discipline authority: jargon whitelist/blacklist, context floor/ceiling and adjudication order, mechanical verdict questions, the closed 11-class surface table, one global reader baseline plus its override protocol
  ✅ templates/instructions-template.md (+ mirror + .specify/instructions.md) — new ambient `## User-Facing Comprehension` summary+pointer section between Token Efficiency Discipline and Dogfooding Practice
  ✅ tests/contract/test_user_facing_comprehension_doc.py / _section.py / _pointers.py + test_constitution_double_landing.py — guarding contracts
  ⚠️ 7 of the 8 interface-class rule sources still lack their one-line pointer (only `shared/guidelines/confirmation-gates.md` is wired); the remaining insertions plus the two content moves are pending
- Follow-up TODOs: (a) the 13 governance-kept gate prompts have a wording obligation now but their individual text has not been reviewed against it; (b) `skills/external/improve-skills/scripts/redline-check.py` has a source/mirror divergence shipped by an unrelated upstream commit — one `sync-mirrors.py --write --only skills/external/improve-skills` away, deliberately not folded into this amendment; (c) the reader-baseline cap counts override *sites* by class, and the by-line reading of that cap is an open question recorded in the feature's clarification log
- Preserved by design: `confirmation-gates.md`'s five criteria sections are frozen byte-for-byte (SHA-256 pinned by contract test) — this feature adds a wording obligation beside them, it does not edit gate criteria

Previous change (1.10.0 → 1.11.0, MINOR): Principle XIV One Source of Truth added — every fact has exactly one authoritative definition point (its owner) and every other location reaches it by reference; discipline anchored at shared/guidelines/one-source-of-truth.md; Principle V's tier roster repaired as the first compliance act; templates/constitution-template.md intentionally left unchanged at the time (independent downstream numbering).
Previous change (1.9.1 → 1.10.0, MINOR): Principle XI Dogfooding materially extended — term definition anchored at shared/definitions/dogfooding-definitions.md § 0, plus two normative rules added ("Fix the mechanism, not just the instance" and "Two hats: framework sources vs client runtime"); the generate-instructions.sh additive section reconcile was the mechanism fix executed under the new rule.
Previous change (1.9.0 → 1.9.1, PATCH): non-semantic reconciliation of Principle V's approved-agent roster with shipped code — Qwen Code and iFlow removed from AGENT_CONFIG in 0c300bc8.
-->

# Spec Kit Constitution

## Core Principles

### I. Specification-Driven Development (SDD) as Foundation
Specifications are the primary source of truth and MUST drive all implementation:
- Code serves specifications, not the other way around
- Specifications MUST be executable and generate working systems
- Every technical decision MUST trace back to specific requirements in the specification
- Specifications MUST evolve continuously based on feedback, operational reality, and changing requirements

Rationale: Eliminates the gap between specification and implementation, ensuring systematic alignment and maintainable software.

### II. Feature-Centric Development
Features are the long-term backbone of the project:
- The Feature Index MUST serve as the single source of truth for all project capabilities
- Every spec → plan → tasks → implement step MUST re-evaluate Feature additions, removals, merges, or splits
- Feature changes MUST be traceable to corresponding spec/plan evidence and recorded in Feature details
- Features MUST be versioned and their evolution tracked systematically

Rationale: Ensures project evolution remains focused on delivering value through well-defined, trackable features.

### III. Intent-Driven Development
Development intent MUST be expressed clearly in natural language and design artifacts:
- Focus on the "what" and "why" before the "how"
- Use rich specifications with guardrails and organizational principles
- Multi-step refinement is preferred over one-shot code generation
- Critical thinking and creativity are amplified through structured processes

Rationale: Enables higher-level collaboration and ensures implementations align with business and user needs.

### IV. Test-First & Contract-Driven Implementation
Implementation MUST follow rigorous quality standards:
- Write or update tests BEFORE implementing new behavior (Red-Green-Refactor)
- Pure functions/utilities MUST have unit tests
- Critical flows MUST have automated regression coverage
- Integration/contract tests MUST cover cross-service communication and external APIs
- Acceptance scenarios from specifications become automated tests

Rationale: Reduces regressions, clarifies intent, and validates real-world behavior beyond unit tests.

### V. AI Agent Integration Standards
AI agent integration MUST follow strict guidelines:
- Only support officially approved AI agents: Claude Code, Codex CLI, GitHub Copilot, Hermes Agent, opencode, and Qoder — the authoritative roster and each agent's tier classification live in `AGENT_CONFIG` / `_ASSISTANT_TIERS` in `src/specify_cli/__init__.py`; where this list and the code disagree, the code wins (Principles VIII and XIV)
- Tiered support classification: Tier 1 agents get priority support with the deepest integration, Tier 2 agents get standard support; which agent sits in which tier is read from `_ASSISTANT_TIERS`, never restated here
- Configuration parsing MUST reject unsupported providers
- Agent capabilities MUST be leveraged for specification interpretation and implementation generation
- Heavy reliance on advanced AI model capabilities for specification understanding is expected

Rationale: Ensures consistent, secure, and maintainable AI integration while focusing on target tools.

### VI. Continuous Quality & Observability
All components MUST be observable, versioned, and maintainable:
- Use structured logs for important events and errors
- Prefer semantic versioning (MAJOR.MINOR.PATCH) for all components
- Document breaking changes and migration notes
- Keep designs as simple as possible; avoid speculative features (YAGNI)
- Linting, formatting, and basic tests MUST pass in CI
- New behavior MUST be reflected in specs/plan/tasks/docs where applicable
- Root-cause over "good enough": when results fall short of the stated bar, locate and fix the root cause rather than settling near the threshold
- **Symptom suppression is not a fix**: commenting out the code that fails to compile, skipping or muting a failing command, or excluding a failing check MUST NOT count as solving a problem; whether a problem is solved MUST be judged at the whole-run level, never by one step turning green
- **Version control is the backup**: under version control, a `.bak` / `.backup` / `.orig` copy MUST NOT be created to preserve a file; delete what should go — history is an unambiguous backup and a random copy is not

Rationale: Makes systems debuggable, upgradable, maintainable, and ensures consistent quality.

### VII. Specification-Plan-Task-Implementation Workflow
The SDD workflow MUST be followed rigorously:
- **Specification Phase**: Define comprehensive requirements, acceptance criteria, and constraints
- **Planning Phase**: Map requirements to technical decisions with documented rationale
- **Task Breakdown Phase**: Create actionable, atomic tasks from implementation plans
- **Implementation Phase**: Execute tasks according to plans, generating code from specifications
- Each phase MUST validate against the Feature Index and update it as needed
- **Workflow Gates (NON-NEGOTIABLE)**:
  - **Feature reuse-first**: bind evolution/refactor specs to an existing Feature (many-specs-to-one-feature); create a new Feature only when none fits
  - **No status regression**: appending an evolution spec to an `Implemented` Feature keeps it Implemented; never revert to Planned
  - **Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`
  - **Deferred tasks are first-class**: work that cannot run this session is marked `[~]` with `<!-- deferred: reason -->`, never left as `[ ]`
  - **Template-only features**: features with no executable runtime code judge Test-First as Partial (justified) — "tests" verify template content, canonical paths, and structure instead

Rationale: Provides systematic structure for transforming specifications into working systems while maintaining traceability.

### VIII. Code as the Single Source of Truth
Source code is the authoritative record of the system's ACTUAL state:
- Source code MUST be treated as the single source of truth for how the system currently behaves; documentation, specifications, and plans express INTENDED or TARGET behavior that may not yet be realized
- When establishing or citing facts about current behavior, code MUST take precedence over documentation, UNLESS a document is explicitly designated as authoritative for that fact
- When code and documentation disagree, the divergence MUST be treated as a signal to update the documentation (or to flag the code as not yet implementing the intended goal) — never as license to trust the document as current reality
- Fact-checking, analysis, and troubleshooting MUST verify claims against the code first, then reconcile documentation

Rationale: Specifications and docs describe where the project is going; code describes where it actually is. Trusting docs as current reality propagates drift and errors. This principle complements Principle I (specs drive what SHOULD be built) by fixing code as the record of what IS.

### IX. Framework Scope Discipline (No Over-Engineering)
Spec Kit is a documentation/prompt framework, NOT a runtime platform or agent execution engine:
- Every "adopt / sync / add" decision MUST be measured against this scope; features that assume a multi-agent runtime, workflow execution engine, or remote-download platform are OUT of scope unless explicitly justified
- Supervisor / orchestration constructs are PROMPT INSTRUCTIONS interpreted by an AI agent, never runtime schedulers
- Upstream changes, security fixes, and dependencies are adopted only when they fit this scope — a fix for functionality this project does not use (e.g. remote catalog download) is NOT applicable
- Prefer the simplest artifact (template / prompt / doc) that satisfies the need; reject speculative infrastructure (YAGNI applied at the architectural level)

Rationale: The single most-reused decision standard across the project's history. Assuming an upstream "runtime platform" trajectory or over-building infrastructure repeatedly wasted effort; anchoring to "framework, not runtime" keeps scope honest.

### X. Documentation Naming & Location Conventions
Markdown documents MUST follow naming and location conventions so that names and paths carry meaning:
- **Reserved Filenames (保留文件名) — strict blocking**: analogous to reserved keywords in a programming language, ALL-CAPS document names are **reserved identifiers**. Each reserved name is defined in a registry entry carrying its **fixed semantics AND registered location**, and may appear ONLY at that location with that meaning. Currently registered (location: project root): `README.md` (root entry indexing all of `docs/`), `ARCHITECTURE.md` (one-page summary of concepts + decisions), `CONTRIBUTING.md` (contribution entry), `CHANGELOG.md` (self-contained timeline). User documents MUST NOT use a reserved name; a document with similar semantics elsewhere MUST use a lowercase alternative — directory indexes use `index.md`, never a nested `README.md`. The registry is extensible: registering a new reserved name requires recording both its semantics and its location. Scope: the managed documentation space (project root + `docs/`); enforcement is a deterministic check of `/speckit.docs`
- **Path is semantic**: a document's meaning derives from its full path, not its filename alone — `docs/team/overview.md` is the overview of the *team* concept. Place documents so `<area>/<topic>.md` reads as "the `<topic>` of `<area>`", and reuse generic lowercase filenames (`overview.md`, `design.md`, `index.md`) scoped by their directory rather than inventing globally-unique names
- **Tool/framework-mandated names are non-negotiable**: files whose names are dictated by an external tool or framework are exempt from the reserved-name blocking and MUST match that exact pattern and location — e.g. GitHub Copilot commands MUST be `.github/prompts/<name>.prompt.md`; tool instruction aliases (`CLAUDE.md`, `QODER.md`, `AGENTS.md`, …), `LICENSE`, and `skills/*/SKILL.md` keep their mandated names and MUST NOT be renamed or "normalized" to project conventions

Rationale: Consistent, path-aware naming keeps documents discoverable and preserves the meaning encoded in a document's location. Treating ALL-CAPS names as strictly reserved identifiers (name = semantics contract) prevents silent semantic collisions — a `README.md` buried in a subdirectory would falsely claim root-entry semantics; `index.md` says exactly what it is.

### XI. Dogfooding (Self-Application)
The framework's developers and users are tightly linked — often the same team — which enables smooth use→feedback→iterate loops. Spec Kit MUST practice Dogfooding through its existing loop mechanisms, never through new parallel machinery. **Term definition**: "Dogfooding" is defined canonically in `shared/definitions/dogfooding-definitions.md` § 0 (using the tool/framework to develop the tool/framework itself — the compiler self-hosting analogy); every mention of the word in project documents carries that definition by reference:
- **Self-application (bootstrap discipline)**: Spec Kit's own feature evolution MUST go through its own SDD workflow (spec → plan → tasks → implement). Like a compiler achieving self-hosting or an operating system bootstrapping itself, a project that provides development-assistance capabilities proves them by developing itself with them first — only a tool that performs well in its own engineering has earned the credibility to assist other projects
- **Deviation logging**: when a change legitimately bypasses the self-application workflow (e.g. an emergency fix), the deviation and its reason MUST be logged in the affected spec directory (`.specify/specs/<key>/`) or in `.specify/memory/` governance documents — never silently
- **Fix the mechanism, not just the instance (修复落机制侧)**: a defect observed in an artifact that a mechanism (template, generation/refresh command, reconcile flow, guarding contract) repeatedly produces is an *instance*; hand-patching the artifact is a Problem Fix that never propagates. Before repairing any non-one-off artifact, the agent MUST identify the producing mechanism and land the fix there (Mechanism Fix), so the next execution of the corresponding command carries it into this repo's live files and every downstream project naturally. An instance-side patch is permitted ONLY as temporary stabilization while the mechanism fix is pending, and MUST be logged with the pending mechanism-side follow-up. Concept authority: `shared/definitions/dogfooding-definitions.md` § 1
- **Two hats: framework sources vs client runtime (两顶帽子)**: this repository is simultaneously the framework's source (`skills/`, `templates/`, `scripts/`, `shared/`, `src/specify_cli/`) and one of its own client projects (`.specify/`, installed via the same init/refresh flow every downstream project uses). Direct edits to this repo's `.specify/` runtime copies are client-side instance fixes — they never reach other client projects. A fix intended for ALL consuming projects MUST land in the framework sources and ride the publish → install → `specify init` flow; before any edit the agent MUST name which hat it is wearing. Concept authority: `shared/definitions/dogfooding-definitions.md` § 2
- **Loop A (framework-level, existing)**: every project using Spec Kit helps improve Spec Kit via the existing feedback chain (record → threshold prompt → package → manual submission to the install-source repo); this path is identified and surfaced, not rebuilt
- **Loop B (project-level, existing capabilities)**: downstream projects reuse the framework's shipped capabilities (feedback engine, memory, history, review, task records) to build the same use→feedback→iterate loop for their own product
- **Advisory only**: toward downstream projects Dogfooding is an advisory principle delivered as guidance; adoption MUST NOT be enforced through blocking gates, and this principle MUST NOT justify adding new recording, statistics, or reminder systems (see Principle IX)

Rationale: Dogfooding's essence is replacing hypothetical design with real working scenarios. The loops already exist in the framework; naming them in governance keeps the framework honest (it must eat its own dog food to ship) while keeping scope disciplined (identification over invention).

### XII. Tool Reuse Over Ad-Hoc Generation
A **Tool** is a named, pre-verified, reusable definition of one concrete capability (`.specify/memory/tools/<name>.md`) — an abstraction layer between an agent's intent and the environment's reality, defined canonically in `.specify/shared/definitions/tool-definitions.md`. Tools exist because the unmediated alternative fails in two ways: the same logical capability differs by command name, version, version-specific flags, CPU architecture, and OS; and for anything non-trivial an LLM otherwise writes throwaway script code that varies in quality and correctness **between runs**.
- **Reuse before generating**: before generating script code to perform a complex or repeatable action, an agent MUST look for an existing Tool and reuse it when one covers the capability. Where no Tool exists, writing the code is the expected outcome — and a capability worth repeating SHOULD be offered for promotion to a Tool
- **Records outrank model knowledge**: when a Tool record exists, its `## Behavioral Rules` are authoritative; where the record and the model's training knowledge disagree, the record wins
- **Verified, not assumed**: a record MUST NOT claim a version, platform, or CPU architecture it was not verified against. Environment applicability states what was observed and leaves the rest unstated; a `Draft` record is incomplete by definition and MUST NOT be invoked
- **Cheap by construction**: the gate is a lookup plus a decision — it MUST NOT block work, MUST NOT apply to ordinary one-off reads/greps/single obvious commands, and MUST NOT justify new tracking or enforcement machinery (see Principle IX). Its operational form is the existing convention `.specify/shared/workflow/tool-reuse-gate.md`

Rationale: reproducibility and cost both degrade when every run re-improvises how to do the same thing. Pinning a verified invocation once buys stability (identical behavior across runs, sessions, and agents) and efficiency (no re-deriving or re-validating the invocation, so less inference overhead) — while keeping the mechanism to a lookup rather than a new subsystem.

### XIII. Better-Harness Orientation (Improvement North Star)
All of Spec Kit's improvement mechanisms serve one explicit, shared goal: making every project a **better harness** for agent work — an environment in which an AI agent can understand the task, execute on supported and repeatable paths, validate its changes, deliver safely, and carry lessons forward:
- The goal model — the feedforward/feedback loop and the five Agent Work Loop dimensions (Task Understanding, Controlled Execution, Change Validation, Reliable Delivery, Learning Capture) with their mapping to Spec Kit mechanisms — is defined once in `.specify/shared/guidelines/better-harness.md`; improvement units MUST reference that anchor, never fork or restate it
- The feedback mechanism (Loop A/B carrier), the evidence layer, and the create-*/improve-* skill families are instruments of this goal; when motivating or prioritizing an improvement, units SHOULD name the dimension it strengthens instead of inventing ad-hoc categories
- Evidence discipline governs every improvement claim: a configured asset proves at most that a mechanism exists (configured ≠ used); `Unobserved` evidence MUST NOT be treated as a defect or a conclusion; "improved" MUST only be claimed from comparable before/after evidence
- This principle adds orientation, not machinery: it MUST NOT be used to justify new scoring systems, maturity reports, recording engines, or runtime evaluation platforms (Principle IX), and it does not alter the feedback red lines (framework-only target, user-data optionality, zero automated transmission)

Rationale: The feedback mechanism and the improve-* skills each carried their own discipline but no named common goal. Naming the goal — adapted from the open-source Better Harness model, whose evidence-state vocabulary the evidence layer already uses — lets every flow answer "which part of the harness does this strengthen?" and keeps improvement work evidence-honest.

### XIV. One Source of Truth (Authority & Reference Discipline)
Every fact — a concept's meaning, a normative rule, a threshold, an enumerated list, a configuration value, a count — MUST have exactly one authoritative definition point (its **owner**), and every other location MUST reach it by reference:
- The discipline — owner declaration, the owner-selection order (code → machine-generated artifact → authored document), the conditions under which a duplicate is legitimate, the counts/enumerations rules, and the disagreement procedure — is defined once in `.specify/shared/guidelines/one-source-of-truth.md`; every command, skill, agent, and shared document MUST reference that anchor, never restate it
- **Reference, not copy**: a consuming location cites the owner's path (plus a section anchor where the fact is one section of a larger owner) and MUST NOT restate the owner's table, threshold literal, or enumeration. A summary pointer is permitted only while a reader who intends to act must still open the owner
- **Only three duplicates are legitimate**: a machine-regenerated copy (mirror, per-tool copy, generated index — never hand-edited, with a regeneration command AND a drift check), a literal pinned in a test in order to fail when the owner changes, and a dated record that is never cited as current reality. Any other repetition of a fact MUST be converted into a reference
- **Repair direction**: on a disagreement, the owner is authoritative and every diverging location is stale. The repair MUST convert the copy into a reference rather than re-word it to agree — correcting a copy is an instance fix, removing its ability to diverge is the mechanism fix (Principle XI). Where no owner exists, designating and declaring one is the first act of the repair
- This principle adds a way of writing, not machinery: it MUST NOT be used to justify a duplicate-fact scanner, an authority registry, or any other new tracking system (Principle IX). Enforcement is review plus targeted contract tests where a fact matters enough to guard

Rationale: Facts restated in several places are not merely redundant — they disagree silently, and a reader cannot tell which copy is current. This project has repeatedly hand-corrected the same stale counts and rosters only to watch them drift again, because correcting a copy leaves the copy. Principle VIII settles *which* source wins for facts about actual behavior; this principle generalizes the question to every kind of fact and fixes the matching obligation on the consuming side — reach the owner, never restate it.

### XV. User-Facing Comprehension (No Jargon, With Context)
Every message this project's flows send to a human MUST be readable by someone who did not take
part in the run, which bounds both its vocabulary and the context it carries:
- The discipline — the permitted-jargon whitelist, the forbidden-jargon blacklist, the context
  floor and ceiling, their adjudication order, the closed enumeration of governed interface
  classes, and the reproducible verdict questions — is defined once in
  `.specify/shared/guidelines/user-facing-comprehension.md`; every command, skill, agent, and
  shared document MUST reference that anchor, never restate it.
- **Jargon is bounded, not banned**: a term may stand unexplained only where a closed whitelist
  condition holds, and anything outside that whitelist counts as a violation. Internal
  identifiers and engine call forms MUST NOT reach a reader who has a user-facing path
  available, and an abbreviation first used within a consumption unit MUST be annotated in
  place — the duty is accounted per consumption unit, not per session, because a reader may
  encounter one message alone days later.
- **Context is bounded in the same breath**: each message MUST carry the facts a reader needs in
  order to act without opening another artifact, and MUST reach everything else by path
  reference. Restating an artifact the reader could open themselves MUST NOT be counted as
  supplying context, at any length.
- **Judgement is reproducible, not taste**: two independent reviewers applying the criteria to
  one message MUST reach the same verdict. A disagreement is a defect in the criteria and MUST
  be repaired there, not resolved by picking a reviewer.
- **One reader baseline, overrides declared at the class**: the global baseline reader is
  defined once in the discipline's truth document; an interface class MAY declare a stricter
  baseline at its own rule source, taking effect where declared and MUST NOT written back into
  the truth document.
- This principle adds a way of writing, not machinery: it MUST NOT be used to justify a jargon
  linter, a wording scorer, a maturity report, or any other new tracking system. Enforcement is
  review plus targeted contract tests where a rule matters enough to guard.

Rationale: an unreadable prompt does not fail loudly. A reader who has to decode a term guesses
and then acts confidently on the wrong meaning, and a reader who has to page away for context
answers a different question — both look like a completed flow while the decision goes wrong.
This project already applied the rule in many flows without ever defining it, so the same
obligation was restated in dozens of places and had drifted between them; naming the owner is
what makes the rule enforceable and Principle XIV's first application to prose aimed at humans.

### XVI. Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest)
An anomaly found mid-run MUST be triaged before it is acted on, so that a wrong premise stops at
the point where it is discovered instead of spreading into every artifact built on it:
- The discipline — the binary triage criterion, the two closed lists, the surface-report form, the
  bidirectional growth rule, and the boundaries with adjacent disciplines — is defined once in
  `.specify/shared/guidelines/fast-fail.md`; consumers MUST reference it, do not restate it.
- Triage MUST be binary and decidable: resolving the anomaly either needs correction, meaning
  exactly one reading is consistent with the recorded intent, or it needs decision, meaning a
  choice between readings or intent that no artifact records. Correction is repaired in passing
  and disclosed at wrap-up; decision halts at the anomaly point and hands the user a surface
  report. A severity scale or an undecidable middle tier MUST NOT be substituted for that
  question, and a list hit MUST NOT be read as a licence — the criteria outrank list membership.
- A green check MUST be treated as a claim, not as evidence: where a check would not go red if
  its subject broke, that pass MUST be reported as a fast fail rather than cited as proof.
- Subagents MUST be injected at dispatch: a standing instruction layer cannot reach them, because
  a subagent's prompt derives from its own definition and dispatch payload rather than from the
  orchestrator's conversation. The caller MUST carry the clause into every dispatch and MUST
  require an explicit anomaly line on return, so silence is never read as clean.
- This principle adds a way of triaging, not machinery: it MUST NOT be used to justify an
  anomaly-detection engine, a triage scorer, a maturity report, or any new ledger or registry.

Rationale: a silently repaired anomaly yields a green run and a wrong artifact, and the wrong
artifact is then cited downstream as a verified premise. Repairing in passing is right for a
correction and catastrophic for a decision, yet the two look identical to anyone who only sees
the green — so the distinction has to be made at the moment of discovery, by a criterion that
two independent reviewers can apply and agree on. This project already practiced the rule in a
dozen unrelated flows (writability pre-probes, premise re-measurement, non-parallel failure
halts, two-strike stagnation escalation) without ever defining it, so the same obligation was
restated in scattered places and had drifted between them; naming the owner is what makes it
enforceable, exactly as Principle XV did for prose aimed at humans.

### XVII. Directory Governance (Named, Documented, Ignored When Temporary)
Every directory in this repository MUST exist for a documented reason, under a documented
name, with a documented meaning:
- The rules — naming, the registration obligation, the index of owner documents, and the
  temporary-directory requirement — are defined once in
  `.specify/shared/guidelines/directory-governance.md`; consumers MUST reference it, do not
  restate it.
- A new top-level directory, or the first of a new kind under an existing tree, MUST be
  registered in its area's directory map in the same change that creates it; a directory
  whose meaning is documented nowhere MUST NOT be created.
- Directory names MUST be lowercase kebab-case and read as the concept they hold, following
  the path-is-semantic rule of Principle X; tool/framework-mandated names MUST NOT be
  renamed.
- A temporary or scratch directory MUST use a sanctioned root and MUST already be matched by
  `.gitignore` before its first write inside the repository; roots, cleanup, and exceptions
  are owned by `.specify/shared/guidelines/temp-directory-discipline.md`.
- This principle adds a naming and registration obligation, not machinery: it MUST NOT
  justify a directory scanner, a registry generator, or any new tracking system.

Rationale: an unowned directory is a silent claim on the repository's structure — it appears
with no stated purpose, survives by inertia, and later readers cannot tell a deliberate
layout from leftover scratch. Documenting name and meaning at creation is one sentence of
work that keeps the tree legible; the temporary-directory rule extends the same discipline to
data that must not outlive its work item.

### XVIII. Grounded Naming
A name is load-bearing information that links an entity into the project's knowledge network,
so naming MUST NOT be improvised; when a name must be chosen, the first available source in
this order decides:
- User instruction — a name the user stated MUST be used verbatim.
- Project convention — an established naming rule (style guide, directory convention,
  glossary term) MUST win over personal preference.
- Sibling imitation — with no rule, the name MUST follow the closest same-kind siblings
  already in the codebase.
- Own choice — only when none of the above applies MAY a new name be invented, and it MUST
  describe what the entity is or does, not where it happened to be used.
- A rename that a higher-priority source mandates MUST be carried through every reference
  in the same change.

Rationale: a name is how every later reader, search, and agent finds an entity and connects
it to related concepts. An improvised name silently breaks those links, so the cheapest
correct decision is always the one an existing authority already made.

### XIX. Self-Explanatory Structure (不言自明)
Names, paths and structures MUST carry the information their user needs, judged from the
user's view rather than from how clear the implementation looks internally:
- It MUST be the user's view that decides, not implementation-internal clarity: information
  a program can infer without context does NOT count as reachable.
- The ceiling is that the user sees the needed information directly; the floor MUST be no
  more than one simple command, and a satisfied floor is sufficient to support a change.
- The principle MUST NOT be used to justify preventive redesign — a concrete user
  information need MUST be named before it applies to anything.
- Each optimization task MUST raise at most one information dimension, and a reconcile
  mechanism MUST be how that dimension lands.
- An encoded attribute MUST keep its original source of truth, and names and paths MUST stay
  projections of it, reconciled to it rather than edited into a second owner.
- The full definition is owned by `.specify/shared/definitions/self-explanatory-definitions.md`
  and MUST be referenced, not restated, here; the framework's own source copy of this owner
  stays at `shared/definitions/self-explanatory-definitions.md` and MUST NOT be the path a
  downstream project is told to open.

Rationale: a structure that carries no user information forces the user to open files or
ask a maintainer before they can filter, sort or judge the system. Naming the information a
structure must carry keeps it legible at the entry point instead of only from inside.

### XX. Efficient Test Execution (Concurrent by Default)
Test coverage is a necessary condition for quality and never a sufficient one: a suite that
exists but is not actually run protects nothing, so the cost of running it is a quality
attribute in its own right, at the same tier as coverage, and MUST be treated as one:
- Test execution efficiency MUST be judged by the criterion owned at
  `.specify/shared/guidelines/test-execution-efficiency.md`, which is also the only
  definition point of the choice between process-level parallelism, asynchronous
  concurrency and neither, of the isolation preconditions that make parallel execution
  legitimate, and of the ways of being faster that are never admissible; consumers MUST
  reference it, do not restate it.
- Where that criterion is met, efficiency MUST be a releasable requirement: a change MAY be
  refused for exceeding it, and a faster run MUST NOT be bought by shrinking the selection,
  skipping, declaring flakiness, or retrying until green.
- Before any execution mode is changed, the isolation preconditions MUST hold on measurement
  — compared by failure name against serial execution — not by reading the tests; a
  precondition that does not hold MUST be repaired before parallelism is enabled.
- This principle applies to every project that builds a test framework or writes test cases,
  and not only to this repository; the defaults and parameters of a concrete runner remain
  the runner's own.
- Where this principle and the existing test-quality principles both speak, the split is
  fixed: this one governs what tests cost to execute, the others govern what test exists and
  when it is written — an overlapping obligation is a defect to repair, not a duplicate to
  keep.
- This principle adds a criterion, not machinery: it MUST NOT justify a duration registry, a
  slow-test ranking, a coverage-versus-time report, or any other standing measurement surface.

Rationale: coverage answers whether a path is tested at all, never whether those tests still
run, and the two fail independently — an idle suite keeps its coverage number and loses all
protection while every report stays green. Naming execution cost as a quality attribute keeps
the cheaper-to-run suite from becoming a suite nobody runs.

### XXI. Script Interface Contract (Declared, Zero-Side-Effect)
Every functional, non-read-only script in this project — and in every project initialised from this
framework — MUST answer three questions before it does anything else:
- A flag present anywhere on the command line MUST win: `-h` and `--help` MAY change nothing,
  `--version` MUST print one machine-readable identity line, and every question they answer
  MUST be answered before any action, write, backup or confirmation prompt.
- An undeclared option MUST be rejected with a non-zero exit and a recognizable error, never
  silently ignored and never allowed to reach the main action, including after a bare `--`.
- Any file that acts when run directly MUST satisfy the same contract whether another file
  also sources or imports it; a script is a script for that reason alone.
- A pytest module, a pure library, and a read-only script MUST be treated as
  outside the REQUIRED set
  (`--help`/`--version` are recommended for a read-only script and optional elsewhere); the
  owner document owns the mechanical bases (`pytest-module`, `optional-read-only`, `out-of-scope`,
  `historical-record`).
- The rule MUST be pointer, not copy: this principle names its owner document and MUST NOT
  restate that document's label set or classification steps, and neither MUST any other
  surface that carries the rule.
- The rule MUST NOT justify a second checker, an extra command, or a new mandatory workflow
  step: it is enforced on the surfaces that already exist.

Rationale: a script that writes something as a side effect of being asked what it does
destroys the one safe move a reader has. The standalone points above are the non-delegable
core, the full definition (candidate derivation, classification, flag content, the
zero-side-effect boundary, unrecognized-option rejection, exemptions) lives at
`.specify/shared/definitions/script-interface-definitions.md` and MUST be referenced, not
restated, here; the framework's own source copy of that owner stays at
`shared/definitions/script-interface-definitions.md` and MUST NOT be the path a downstream
project is told to open. The rule binds framework scripts, scripts of downstream projects and
third-party scripts alike, and it does not expire because a script was distributed rather than
authored here.

### XXII. Re-Anchoring (不忘初心 · 温故而知新)
Every agent in this project — the driver and every dispatched subagent — MUST keep its original
task and rules in view, and MUST re-confirm them after every core step:
- **不忘初心 (Never Forget the Initial Rules and Task)**: the entry anchor MUST persist BOTH the task
  anchor (goal verbatim, non-goals, acceptance authority, stage plan, decision gates) AND the RULE anchor
  (the operating rules in force: unattended / no approval request / U4 -> next stage / spine before action /
  workspace guard / fast-fail / the gate discipline / budget and report discipline). A compaction, handoff or reentry MUST resume
  from that anchor, never from memory or impression.
- **温故而知新 (Review the Old, Know the New)**: after every core step (stage U4, package
  boundary, checkpoint, subagent return), the agent MUST run compact -> reload -> evaluate and
  answer the five rule-first direction questions, recording one of `on-track` / `correction-applied` /
  `decision-needed`. The review's primary object is the RULES: the current and next action already
  carry the goal, while a dropped rule (e.g. "unattended") leaves no trace in them. Only
  `decision-needed` is surfaced; the audit is a statement, never an approval request.
- The reload is tiered: T0 (the anchor digest at every core step), T1 (the rule digest at stage
  boundaries, after a detected compaction and after a subagent turn-limit stall), T2 (the full
  manual only when a dispatch form is unclear or a stall is handled). A full reload after every
  tool call MUST NOT be substituted — it is ceremony that buries the anchor.
- The full definition (the two concepts, the tiers, the agent obligation and its boundaries)
  lives at `.specify/shared/definitions/re-anchoring-definitions.md` and MUST be referenced, not restated, here.
- This principle adds a reviewing habit, not machinery: it MUST NOT justify a new scorer, a
  ledger, a scheduler or a second checkpoint system.

Rationale: a long run's most expensive failure is silent drift — the loop keeps executing while
the original direction has been lost. Rules loaded once at the start do not survive compaction;
a persisted anchor plus a periodic review does, and it costs one cheap reload per core step.

### XXIII. AI-Generated Code Review Policy
Code review follows the authorship of the change, so that a reviewer can always judge the
work it reviews:
- Human-written changes MUST be reviewed by humans through the git-branch-based review flow:
  the change is proposed on a feature branch and merged only after human review approval.
- AI-written changes MUST be reviewed by AI; that review flow is a direct merge to the
  declared trunk, with no pull request opened, followed by an AI review pass that reads the
  merged git history.
- A change with mixed human and AI authorship MUST follow the human review flow.
- The declared trunk, branch model and close-out discipline MUST be read from
  `.specify/workflow/git.md`; this principle states who reviews, never which branch exists.
- An AI review MUST read the merged git history (commits, diffs and messages) as its review
  record, and MUST NOT depend on a separate review ledger or approval gate.
- This policy MUST be the single authoritative statement of review ownership; any
  instructions-level review policy MUST point to this principle instead of restating a
  divergent rule. It governs the git-level review flow only; SDD artifact reviews and
  quality gates remain in force.

Rationale: review is useful only when the reviewer can judge the work, and authorship is the
stable discriminator between human and AI changes. Collapsing both flows into one either
burdens humans with reviewing machine output they did not write or lets AI-generated changes
bypass review entirely; matching the review to the author keeps both flows accountable.

### XXIV. Surface Interface Classification (表面接口分类)
Every command and every skill is a surface with exactly one facing, and the facing decides the
supported default experience:
- A human-facing surface (`external`) is reached by a person expressing intent in natural
  language; its default response is a human-readable answer — a summary, a status or one
  concrete clarifying question — and MUST NOT be a program syntax manual.
- A machine-facing surface (`internal`) is reached through a declared programmatic contract
  (invocation, inputs, outputs, failure) and MUST NOT be registered as a human entry.
- Every surface MUST declare its classification; the declaration is read from its marker and
  MUST NOT be inferred from executor type, model, prompt wording, author or self-description.
- The principle, the closed vocabulary, the human response contract and the programmatic
  contract MUST have exactly one owner document,
  `.specify/shared/definitions/surface-interface-definitions.md`, and MUST be referenced, not
  restated; the marker's key and grammar stay owned by
  `.specify/shared/definitions/script-interface-definitions.md`.
- Enforcement is the read-only checker `.specify/scripts/python/surface-interface-check.py`; a
  defect is named, never silently repaired.
- This principle adds an interface obligation, not machinery: it MUST NOT justify a new
  dispatch channel, a network surface or a second classification data file.

Rationale: the surface's consumer decides its default shape. Mixing the two — answering a
person with a flag matrix, or feeding a machine prose — makes both paths unusable; one
declared facing keeps the human path valuable and the machine path decidable.

### XXV. Commission Fidelity (委托保真)

Every flow that restates a user commission before acting — a thinking summary, a task brief, a dispatch payload, a translated prompt — MUST preserve the commission's semantics across **every** restatement and **every** language hop:

- **原文即准（The original is canonical）**：用户委托的原文与其原语言 MUST 作为规范工件保留在流程记录中；任何摘要、转述、翻译都是它的**投影**，MUST NOT 取代它。驱动执行的提示词 MUST 内嵌原文块或按稳定锚点引用它。仓内既有先例：`requirements.md` 的 `**Input**: User description: "…"` 逐字保留原文——本原则把这一既有做法推广为所有行动前转述的通用义务。
- **保真台账（Fidelity ledger）**：每一次转述 MUST 附一份台账，逐条记录 `carried`（原样承载）/ `renamed`（术语归一，且 MUST 保留用户原词为别名）/ `dropped`（丢弃，附处置：`deferred` / `excluded-with-reason` / `asked`）。无台账的转述是缺陷；**静默丢弃被禁止**，「看起来不重要的修饰」不构成丢弃理由。
- **要件四类（Load-bearing classes）**：**范围量词**（所有/多种/至少/恰好）、**质量约束**（精准/严格/不得）、**受众与受益**（供谁读、供谁复用）、**情态与顺序**（可以/必须；入口 ≠ 范围；示例 ≠ 全集）是承载语义的四类要件。每一件 MUST 被显式承载或被显式处置；判别测试一问即可：**删掉它，交付物会不会变？** 会变即要件。术语归一 MUST NOT 抹掉用户区分过的两个词（如案例中「设计模式」与「设计模型」并存，未经确认不得合并）。
- **回译校验（Back-translation check）**：在据转述行动之前，代理 MUST 从**执行文本**回译重建委托，并与原文逐要件比对；重建不出的片段 MUST 进入台账；改变范围、质量或受众的缺口 MUST 以提问（交互）或具名裁定（无人值守）处置，MUST NOT 静默压缩后继续。
- **两跳同规（Both hops, one discipline）**：同语摘要与跨语言转译是同一义务的两次执行；第二跳 MUST NOT 以「第一跳已保真」为由免除台账与回译；跨语言载荷 MUST 携带原文锚点，使执行层能独立发现漂移。
- **边界与执行形态**：适用于一切**在行动前转述委托**的流程（thinking 摘要、任务 brief、派发载荷、评审记录），交互式与无人值守同规——交互式以提问处置缺口，无人值守以台账处置并在收尾披露。本原则增加一种写作与核对方式，**不新增** linter、评分器、登记系统或流程步骤（Principle IX）；执行是评审加按需的定向契约测试。完整纪律（台账字段封闭集、要件分类的判别程序、回译程序、适用面映射）由 `shared/definitions/commission-fidelity-definitions.md` 拥有，其余位置 MUST 按路径引用、不得复述。

Rationale（案例即证据）：委托「梳理项目中**多种** terraform 设计模式、以**精准语言**落档、**供其他项目参考借鉴**、可**先**从 remote_state 梳理入手」；同语摘要把「多种」收缩为单一模式、把「可以先」的入口升为主任务，跨语言转译再丢掉「精准」与受众，三次丢失均无可检出的载体，因为原文从未被保留为规范工件。当转译可以静默替换原文时，代理会**以更窄的范围正确地做错的事**——每个下游步骤都自洽，只有交付物比委托小。与 XV 互补（XV 管输出读者、本条管输入代理）；与 XXII 互补（XXII 保规则、本条保委托语义）；与 XIV 同向（XIV 给事实一个 owner，本条给委托一个规范锚）。

### XXVI. Gitignore Discipline (忽略纪律)

A project's `.gitignore` and its patterns are the authoritative carrier of the project's will
about what MUST NOT enter version control; framework flows and agents MUST respect them:

- **Authority (权威载体)**: every git-applicable ignore layer — root and nested `.gitignore`,
  `.specify/.gitignore`, `.git/info/exclude` and global excludes — is interpreted by git's own
  matching semantics; flows MUST query state with `git check-ignore` and MUST NOT build a
  second matcher.
- **Hard prohibition (硬禁止)**: outside the closed exception set, agents and framework flows
  MUST NOT create, leave behind, stage or commit any repository file that is neither covered
  by the applicable `.gitignore` nor an intended deliverable of the work item; scratch MUST
  be ignored before creation.
- **Two checkpoints (两个校验点)**: flows MUST check ignore state before the first write and
  MUST gate candidate paths before staging or committing; a violation MUST show the path and
  the reason, and stays governed through `.specify/shared/guidelines/confirmation-gates.md`.
- **Cleanup (清理)**: scratch MUST be cleaned up at work-item end; reversible cleanup runs
  automatically and is reported per `.specify/shared/guidelines/confirmation-gates.md`, while
  destructive or governance-kept actions keep their existing gates.
- **Single owner and scope (单一 owner 与范围)**: the complete rules live in
  `.specify/shared/guidelines/gitignore-discipline.md` and are referenced, not restated;
  this principle MUST NOT justify a new daemon, service, linter, registry or scoring system.

Rationale: an unignored temporary file accidentally committed escapes the project's stated
will about what belongs in version control. Making `.gitignore` the single authority, checking
before write and before staging, and keeping the closed exception set in one owner page closes
the rule gap at its source without adding machinery.

## Spec-Driven Development Workflow

### Research & Context Gathering
- Research agents MUST gather critical context during specification creation
- Investigate library compatibility, performance benchmarks, and security implications
- Organizational constraints MUST be discovered and applied automatically
- Company standards (database, authentication, deployment policies) integrate seamlessly into specifications

### Specification Evolution
- Specifications evolve continuously through iterative dialogue with AI
- AI asks clarifying questions, identifies edge cases, and defines precise acceptance criteria
- Domain concepts become data models, user stories become API endpoints
- Production metrics and incidents update specifications for next regeneration

### Implementation Plan Generation
- Implementation plans map requirements to technical decisions
- Every technology choice has documented rationale
- Every architectural decision traces back to specific requirements
- Consistency validation continuously improves quality throughout the process

## Feature Governance

### Feature Lifecycle Management
- **Draft**: Feature defined, spec in progress
- **Planned**: Spec approved, implementation scheduled  
- **Implemented**: Code changes merged to feature branch
- **Ready for Review**: PR open, tests passing
- **Sealed**: Review concluded and acceptance records complete; the terminal status for new work, and the only status admitted to archive — value domain and transition owner: `.specify/shared/workflow/acceptance-hardening.md` § Feature Status
- **Completed** (legacy): Merged to main, deployed — retained only for records written before `Sealed`; closed for new work (no retroactive rewrite, no downgrade)

### Feature Documentation Requirements
- Each Feature MUST have a detailed Feature Detail document
- Feature Detail MUST include Overview, Key Changes, Implementation Notes, and Related Files
- Feature Index MUST be updated with status changes and last updated timestamps
- Total Features count MUST be maintained accurately

## Governance

This Constitution supersedes all other guidelines and documentation. All development activities MUST comply with these principles.

**Amendment Procedure**: 
- Amendments require formal proposal, team review, and version bump
- Major changes (backwards incompatible) require MAJOR version increment
- New principles or materially expanded guidance require MINOR version increment  
- Clarifications, wording fixes, and non-semantic refinements require PATCH version increment

**Compliance Review**: 
- All pull requests MUST check compliance with core principles
- Feature changes MUST be validated against the Feature Index
- Specification quality MUST be verified before implementation begins

**Version**: 1.23.0 | **Ratified**: 2026-01-30 | **Last Amended**: 2026-12-14
