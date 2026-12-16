# analyze repair round 1 — 128-requirements-sc-acceptance

- Line: `128-requirements-sc-acceptance` · stage: repair (analyze gate 回环 1) · date: 2026-12-16
- Scope: only the 5 independently confirmed HIGH findings (`a1-F001`, `a1-F002`, `a1-F003`, `a3-F001`, `a3-F002`); no other M/L finding, approved FR/SC scope or architecture direction changed.
- Inputs (read-only): `test-evidence/analyze/{a1,a2,a3}-findings.md`; the 5 verdict JSONs (`evidence_supported` / `evidence_not_supported` boundaries); authoritative `requirements.md`, `plan.md`, `contracts/`, `tasks.md`, `.specify/constitution.md`, dispatch brief.
- Boundary discipline: every fix stays inside the `evidence_supported` side of its verdict; no `evidence_not_supported` extrapolation was adopted (e.g. no claim added about implemented runtime behavior; FR-007's wording was not expanded to `tests/contract/**`; T020 was not cited as the conflicting task for a3-F001).
- Write surface: `requirements.md`, `contracts/`, `tasks.md`, plan-owned supporting docs (declared `PLAN-EDIT` minor), `test-evidence/`. `**Input**`, `## Clarifications` history, checklists, `journal.md`, spine and other lines were not touched.
- Fast-fail: `未发现异常`.

## a1-F001 — FR-018 universal quantifier vs FR-009/FR-019 forced `docs/` / `tests/` edits

- Verdict boundary used: confirmed that Req:215 FR-018's "所有改动 MUST 落 framework source (templates/shared/skills/scripts/src) + sync-mirrors.py 同步" is unconditioned, while FR-009 (docs/reference/commands/requirements.md) and FR-019 (tests/contract/** re-pins) are forced edits; measured `scripts/python/sync-mirrors.py` `MIRROR_PAIRS` contains only templates, skills/external, skills/internal, agents, scripts, shared; `docs/` and `tests/` are no-mirror surfaces and are not copied by `copy_local_templates` (`specify init` copies seed/scripts/templates/skills/agents/shared, not `docs/` or `tests/`).
- Before → after:
  - `requirements.md:215` (FR-018): before "所有改动 MUST 落 framework source（…），并经既有投影机制 … 同步到 `.specify/` 镜像（逐字节一致，不手改镜像）" → after scopes the mirror-projection obligation to mirror-paired surfaces (measured six `MIRROR_PAIRS`), and states that `docs/` (repo development docs, not distributed with the framework), `tests/` (repo contract tests and fixtures, no mirror, not copied by `specify init`) and `src/` (if needed) are non-mirror-paired surfaces edited directly with no mirror-projection obligation.
  - `contracts/scope-and-containment.contract.md:14` (C-404): same scoping synchronized in the contract.
- Why within boundary: removes the literal mutual exclusion without changing FR-009/FR-019's forced edit surfaces; uses the measured `MIRROR_PAIRS` and `copy_local_templates` behavior; does not claim `docs/` is distributed nor invent a new distribution mechanism. FR-007's pin wording was left as-is (the verdict's `evidence_not_supported` #1 noted `tests/contract/**` was an extrapolation).

## a1-F002 — FR-022 / SC-009 "existing owner body not rewritten" vs FR-009 designated consumer-surface line rewrites

- Verdict boundary used: confirmed that FR-022 (Req:219) and SC-009 (Req:291) exempted only "指定新增节/指针加法", while FR-009 (Req:206) MUST rewrite existing lines in `shared/guidelines/requirements-guidelines.md` and `docs/reference/commands/requirements.md`; C-205 already declares those designated consumer-surface lines the sole rewrite surface, line-limited to FR-009's listed files and lines.
- Before → after:
  - `requirements.md:219` (FR-022): exception widened to "除指定新增节、指针加法与 FR-009 指定的消费面行改写——该类改写为唯一既有正文改写面，改写范围逐行限于 FR-009 列出的文件与行".
  - `requirements.md:291` (SC-009): same exception boundary mirrored ("除指定新增节、指针加法与 FR-009 指定的消费面行改写，改写范围逐行限于 FR-009 列出的文件与行").
  - `contracts/scope-and-containment.contract.md:18` (C-408): same exception boundary added with pointer to C-205 (see a3-F001 below).
- Why within boundary: adopts C-205's already-declared "sole rewrite surface" boundary verbatim in scope/decidability; does not create any new rewrite surface or relax other owner body lines; FR-009's file/line list is the single limiting set.

## a1-F003 — FR-020/SC-008 and FR-018/SC-005 "相对基线零新增" without baseline referent or comparison unit

- Verdict boundary used: confirmed that FR-020/SC-008 ("scan-confirmation-gates.py 相对基线零新增 blocking 违规") and FR-018/SC-005 ("sync-mirrors.py --check 无新增漂移") named no baseline referent or comparison unit in the clauses or `### Measurement Sources & Collection Methods`; SC-007's five-element form only covered FR-016/FR-022. The verdict explicitly did not assert the truth of the 30/0 reading; this repair measured it read-only before writing: `scan-confirmation-gates.py --summary` → 30 blocking gates / 0 violations, `sync-mirrors.py --check` → six pairs ok + projections ok (rc 0).
- Before → after (all in `requirements.md`, same line numbers):
  - `:215` FR-018 recomputable criterion: baseline referent = feature base commit `3152eaa216f281b881e5df14ca68180fac3e142c` zero-drift state (pre-edit six-pair ok reading at `test-evidence/plan-baseline.txt` § A); comparison unit = pair-level drift output set difference of `sync-mirrors.py --check`.
  - `:217` FR-020: baseline referent = feature base commit `3152eaa216f281b881e5df14ca68180fac3e142c` scan state 30 blocking gates / 0 violations (recomputable with the same script `--summary` on the baseline tree); comparison unit = `--json` gate set difference and `violations` (verdict=auto_execute) set difference (new gate entries = 0, new violations = 0).
  - `:287` SC-005: baseline referent + comparison unit (pair-level drift set difference empty) bound into the criterion.
  - `:290` SC-008: baseline referent (30/0) + comparison unit (`--json` gate set difference and `violations` set difference, no additions) bound into the criterion.
  - `:300` SC-005 Source and `:303` SC-008 Source: same baseline referent + comparison unit named in `### Measurement Sources & Collection Methods`.
  - `:324` A-14: "相对基线" now points to FR-020's baseline referent and comparison unit.
  - `contracts/scope-and-containment.contract.md:14` (C-404) and `:16` (C-406): same baseline referent/comparison unit wording synchronized.
- Why within boundary: names a single fixed baseline referent (feature base commit, already used by SC-007/FR-022) and explicit set-difference comparison units without changing FR-018/FR-020/SC-005/SC-008's scope; records only the measured 30/0 and zero-drift state observed read-only at repair time.

## a3-F001 — C-205 designated rewrite surface vs C-408 added-sections-only; T030/T036 audit assertions

- Verdict boundary used: confirmed that C-205 (`tech-agnostic-exception.contract.md:15`) declares FR-009's designated consumer-surface lines the sole existing-body rewrite surface, while C-408 (`scope-and-containment.contract.md:18`) and tasks T030/T036 (plus Phase 6 Goal and T006) allowed only designated added sections/pointers (byte-unchanged assertion), contradicting T016's existing-line rewrites.
- Before → after:
  - `contracts/scope-and-containment.contract.md:18` (C-408): allowed exception now "除指定新增节、指针加法与 C-205 指定的消费面行改写——该类改写为唯一既有正文改写面，范围逐行限于 FR-009 列出的文件与行".
  - `tasks.md:193` (T006): owner-body zero-rewrite assertion exceptions now include designated added sections, pointer additions, and the C-205 designated consumer-surface line rewrites limited to FR-009 listed files and lines.
  - `tasks.md:254` (Phase 6 Goal): same boundary wording.
  - `tasks.md:259` (T030): audit assertion now "byte-unchanged except designated added sections, pointer additions, and the C-205 designated consumer-surface line rewrites (line-limited to the FR-009 listed files and lines; the sole rewrite surface)".
  - `tasks.md:287` (T036): scope-closure assertion exception updated the same way.
  - `feature-ref.md:44` (SC-009 row): summary aligned with the same exception.
- Why within boundary: C-205 and C-408/T030/T036 now share one allowed set (added sections ∪ pointer additions ∪ C-205 line-limited rewrite surface); the rewrite surface stays narrow and decidable (FR-009's enumerated files and lines only); C-205 itself was not widened.

## a3-F002 — C-301 "指向有效验收场景" undecidable and absent from C-302/C-307/T005/T020/T026

- Verdict boundary used: confirmed that C-301 (`sc-acceptance-coverage-gate.contract.md:11`) required source (b) rows to have a non-empty scenario cell "并指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then）" with no decidable definition, and that the condition was absent from C-302's failure enumeration, C-307's test matrix, T005's 9 fixture pairs, T020's row-validity predicate, T019 and T026. Verdict also noted the forward-looking implementation claim was not observable (tasks all unchecked) — this repair does not assert runtime behavior.
- Decidable definition introduced (single statement in C-301; mirrored in T019 as the owner-section content):
  - scenario cell valid iff non-empty (after stripping, not in blank cell set `""`, `-`, `--`, `—`, `–`) AND satisfies one of:
    1. requirements scenario locator matching `US(\d+)\s*场景\s*\d+` (ranges allowed) whose every `US<n>` resolves to an existing `### User Story <n>` heading in `requirements.md` (match `^\s*###\s+User Story\s+(\d+)\b`);
    2. plan-level Given/When/Then scenario containing the three whole-word markers `Given`, `When`, `Then` in order (case-insensitive).
  - empty cell or non-empty cell matching neither form = invalid row; prose mention still not a link; all rows for one SC still judged; no-SC still yields zero uncovered items; determinism/network/model-free/class-neutral unchanged.
  - Checked against the live consumer `plan.md` § Success Criteria Acceptance Coverage: all 10 scenario cells use `USn 场景 m…` locators resolving to the six `### User Story <n>` headings in `requirements.md`.
- Before → after:
  - `contracts/sc-acceptance-coverage-gate.contract.md:11` (C-301): decidable scenario-cell predicate added; `:12` (C-302): non-empty scenario cell not pointing to a valid acceptance scenario added to blocking failures naming the SC; `:13` (C-303): template guidance must state the scenario cell points to a valid acceptance scenario (pointer to C-301); `:17` (C-307): matrix item (g) added and `duplicate-invalid`'s invalid row designated to prove the valid-scenario-locator predicate.
  - `tasks.md:192` (T005): fixture-set sync — `duplicate-invalid` invalid row defined as a non-empty scenario cell carrying no valid locator beside a valid row (9 pairs and 26-fixture count unchanged, no new EAS member); `:237` (T019): owner-section content carries the decidability definition; `:238` (T020): row-validity predicate and blocking failure enumeration include the scenario-locator predicate; `:239` (T021): template guidance requirement aligned; `:244` (T026): verification checklist adds the invalid-scenario-locator fail case.
  - Supporting plan-owned docs synchronized: `data-model.md:59`, `:62` (E-5), `:69` (E-6 failure class 5), `:109` (E-10 gate fixtures), `:120` (V-5); `research.md:27` (D-4); `quickstart.md:75` (Scenario 3 case list); `feature-ref.md:38` (SC-003 evidence).
- Why within boundary: the condition is now decidable syntactically and cross-checkable against `requirements.md` headings, with no network/model judgement; existing "每条 SC 至少一条有效链接、缺失/悬空/空场景 blocking、确定性、类中立" semantics preserved; no new fixture path or Expected Artifact Set member was added (scope closure preserved).

## Gate readings

See `test-evidence/repair-r1-gates.txt` (validate-requirements 0 error; pre-analyze-check requirements/plan/tasks pass 0 error; validate-tasks PASS; account-clause-coverage status ok 34/34 clauses, FR 22/22, uncovered-beyond-baseline 0; read-only baseline confirmation 30 blocking gates / 0 violations and zero mirror drift).
