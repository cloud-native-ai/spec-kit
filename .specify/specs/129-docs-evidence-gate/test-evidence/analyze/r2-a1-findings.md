# analyze-r2-a1 findings — 129-docs-evidence-gate

- line: `129-docs-evidence-gate`
- run: `r20261216T075246Z-129a`
- package: `analyze-r2-a1` (analyze round 2, full re-run after repair-r1)
- date: 2026-12-16
- read domain (judged): `.specify/specs/129-docs-evidence-gate/requirements.md`; `.specify/specs/129-docs-evidence-gate/checklists/requirements.md`; `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md`; `.specify/features.md` (129 row + header/total); `.specify/features/129-docs-evidence-gate.md`
- write surface: this file only (no existing file modified)
- repair baseline: `62ea611afc5c6d89e30692a3c156c940586bf97b` (repair-r1); in-domain touch = `requirements.md` only (diff re-read). Full re-run over all 5 domain files; reuse = none.
- out-of-domain material is tagged `cross-domain` and is not a judgment basis: `plan.md` / `tasks.md` / `contracts/` / `data-model.md` / `quickstart.md` / `feature-ref.md`, framework sources, dispatch brief, constitution; prior `a1-findings.md` was read only as the round-1 ledger for closure status.

## Round-2 finding counts

- New findings (round 2): CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 1 (total 1)
- Round-1 closure: fixed 2 (`a1-F002`, `a1-F003`); residue still-open 13 (MEDIUM 11, LOW 2)
- Open set after round 2 (carried residue + new): CRITICAL 0 / HIGH 0 / MEDIUM 11 / LOW 3
- C/H validation: no new CRITICAL/HIGH in this package; prior HIGH `a1-F003` was confirmed by round-1 validation and is fixed.

## Round-1 findings — closure status and residue rows

### a1-F001 — MEDIUM (validated: downgraded from HIGH) — underspecification — STILL-OPEN (residue)
- **id**: `a1-F001`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:195` (FR-001), `:325` (SC-009), `:10` (`**Input**`); `checklists/requirements-quality-2026-12-16.md:17-18` (CHK001, CHK002)
- **statement**: FR-001/SC-009 require `**Input**` to contain character-for-character substrings of "派发简报 §1 两条 backlog 原文" but record no durable copy, hash or character-count fingerprint and no comparison-window definition; after temp cleanup SC-009 is not recomputable from the spec subtree.
- **evidence**: `grep -nE '指纹|哈希|sha256|hash' requirements.md` → 0 hits (round-2 rerun); repair-r1 diff touches neither L10, L195 nor L325; CHK001/CHK002 remain unchecked at checklist L17-18. `cross-domain`: `test-evidence/verbatim-check.txt` content not read/verified.
- **propagation_surface**: `SC-009 acceptance criterion → plan/tasks → verbatim evidence (verbatim-check.txt) / implement verification`

### a1-F002 — MEDIUM (validated: downgraded from HIGH) — inconsistency — FIXED
- **id**: `a1-F002`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:204` (FR-004), `:221` (FR-012 Q4), `:345` (Q1), `:348` (Q4), `:185` (Edge Cases), `:102` (US2 #4), `:321` (SC-005)
- **statement**: FR-004/SC-002/SC-005 previously stated pre/post-commit reading equality as a universal claim while the baseline definition only holds when the commit is same-day.
- **closure_evidence**: `62ea611af` rewrote requirements.md L185, L204, L221, L266, L321, L345, L348 to define 「同日」 (= new content commit `%cs` same day as pre-commit baseline, baseline not advanced) and the cross-day `as-of-stale` flip; US2 #4 L102 already carried 同日. `grep -n '同日' requirements.md` → L102, L185, L204, L221, L266, L321, L345, L348. No round-1 flagged locus still asserts unconditional pre/post-commit equality. Residual unqualified wording at FR-013 L222 / US5 #3 L151 is recorded as new `r2-a1-F001`.
- **propagation_surface**: `SC-002 / SC-005 acceptance criteria → FR-013 end-to-end guard → gate-then-commit implementation`

### a1-F003 — HIGH (validated: confirmed) — inconsistency — FIXED
- **id**: `a1-F003`
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:226` (FR-014), `:243` (显式排除项), `:215` (FR-009), `:265` (A-04), `:267` (A-06), `:271` (A-10), `:349` (Q5)
- **statement**: FR-009/FR-010/FR-011 + Q5 made `skills/external/create-docs/references/engine-invocations.md` § Validate the owner that authors baseline schema/flags, while FR-014 and 显式排除项 allowed other owner pages only "必要的指针加法" — mutually exclusive edit surfaces on the same file.
- **closure_evidence**: `62ea611af` rewrote requirements.md L226 (FR-014: "engine-invocations.md § Validate 是该事实的 owner 文档，允许并 MUST 新增/更新基线 schema 与旗标说明的成文小节"; remaining owner pages incl. `SKILL.md` and reference docs other than § Validate only pointer additions), L243 (显式排除项), L265 (A-04), L267 (A-06), L271 (A-10), L349 (Q5). `grep -n '指针加法' requirements.md` → L226, L243, L267, L271, L349; none restricts engine-invocations § Validate to pointer-only. FR-009 L215 "拥有并成文" now consistent.
- **propagation_surface**: `plan Expected Artifact Set / SC-010 allowed-delta → tasks edit scope`

### a1-F004 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F004`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:199` (FR-002), `:200` (FR-003), `:174-175` (Edge Cases); `checklists/requirements-quality-2026-12-16.md:23,25` (CHK004, CHK006)
- **statement**: "剥离行内代码后的散文视图" has no requirement-level stripping mechanics: N-backtick matching, unclosed/odd backtick handling, offset preservation / equal-length masking, and whether the marker offset is located on the masked view while grade/as-of/source fields are parsed from the raw line are undefined.
- **evidence**: `grep -nE '未闭合|偏移|掩码|mask' requirements.md` → 0 hits; FR-002/FR-003/Edge L174-175 untouched by repair-r1; CHK004/CHK006 unchecked at checklist L23, L25. `cross-domain`: contracts C-01/C-02 not read here.
- **propagation_surface**: `SC-001 acceptance criterion → evidence-face implementation (marker detection / field parsing) + fixtures`

### a1-F005 — MEDIUM — inconsistency — STILL-OPEN (residue)
- **id**: `a1-F005`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:221` (FR-012 Q4), `:348` (Q4), `:266` (A-05); `checklists/requirements-quality-2026-12-16.md:61` (CHK027)
- **statement**: FR-012/Q4 call the post-commit equality object "读数三元组" (a triple) but enumerate four components (exit code, evidence face status, finding `(rule, path, line)` set, degradation `(status, path, line, reason)` set); label and list disagree on cardinality.
- **evidence**: `grep -n '三元组' requirements.md` → L215 (unrelated identity triple), L221 and L348 (four components listed); A-05 L266 lists the same four without the word; CHK027 unchecked at checklist L61; unchanged by repair-r1.
- **propagation_surface**: `SC-005 acceptance criterion → contracts/guards comparing pre/post-commit readings`

### a1-F006 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F006`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:209-210` (FR-006/FR-007), `:346` (Q2), `:264` (A-03), `:180` (Edge Cases); `checklists/requirements-quality-2026-12-16.md:36-39` (CHK011–CHK014)
- **statement**: pointer-only token normalization leaves open at requirement level: tokenization rule (boundaries, CJK/ASCII, case folding); frame-word list open-ended ("至少覆盖 … 等") while declared closed by the owner; closed punctuation set absent; conservative cases omit `old == new`, missing first parent, unreadable blob.
- **evidence**: `grep -n '至少覆盖' requirements.md` → L346 only; L209/L210/L264/L180 unchanged by repair-r1; `grep -nE '分词|大小写|tokenizer' requirements.md` → no tokenizer rule; CHK011–CHK014 unchecked at checklist L36-39. `cross-domain`: contracts C-05/C-18 not read.
- **propagation_surface**: `SC-003 acceptance criterion → pointer-only diff implementation + fixture guards`

### a1-F007 — MEDIUM — coverage-gap — STILL-OPEN (residue)
- **id**: `a1-F007`
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:205` (FR-005), `:318` (SC-002), `:232` (FR-017), `:178` (Edge Cases), `:101` (US2 #3), `:345` (Q1); `checklists/requirements-quality-2026-12-16.md:31` (CHK009)
- **statement**: FR-005/Edge Cases require an unborn-`HEAD` repository to keep `not-evaluated` with exit 1, but SC-002 enumerates only three fixtures (untracked fresh / untracked stale / non-git) and FR-017's minimum guard list says "untracked 基线（pass / stale / 非 git）" with no unborn case; no Given/When/Then scenario covers it.
- **evidence**: `grep -n 'unborn' requirements.md` → L205, L263, L345 only (absent from L318 SC-002 and L232 FR-017); L101 US2 #3; CHK009 unchecked at checklist L31; unchanged by repair-r1.
- **propagation_surface**: `SC-002 / FR-017 guard coverage → tasks/tests for untracked baseline`

### a1-F008 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F008`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:215` (FR-009), `:217` (FR-011), `:182-184` (Edge Cases), `:347` (Q3); `checklists/requirements-quality-2026-12-16.md:43-46` (CHK015–CHK018)
- **statement**: validate-baseline requirements leave unstated: (a) schema strictness (extra keys, missing `note`, empty strings, wrong types as input errors); (b) `path` resolution basis for `--baseline <FILE>` and each entry's `path` (cwd vs `<root>`); (c) disposition of surplus duplicate baseline entries beyond `min(violations, entries)`; (d) element schema of the `baseline` object's `known` / `new` / `stale` / `counts` (and the `counts` key set).
- **evidence**: `grep -c '恰含' requirements.md` → 0; L215/L217/L182-184/L347 unchanged by repair-r1; CHK015–CHK018 unchecked at checklist L43-46. `cross-domain`: repair-r1's data-model V-07 change (commit message a2-F001) not read/judged here; the requirement text remains unchanged.
- **propagation_surface**: `SC-004 acceptance criterion → validate output / identity implementation + guard assertions`

### a1-F009 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F009`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:216` (FR-010), `:217` (FR-011), `:184` (Edge Cases), `:347` (Q3); `checklists/requirements-quality-2026-12-16.md:47-48` (CHK019, CHK020)
- **statement**: `--action update-baseline` contract leaves undecided: element shape of `added` / `removed` / `retained`; exit codes on success and malformed existing baseline; idempotence; whether `--note <TEXT>` applies only to new entries or overrides retained notes; whether "冻结" is distinct from `update-baseline`; flag scoping of `--baseline` / `--note` on other actions.
- **evidence**: `grep -n 'update-baseline' requirements.md` → L184, L216, L217, L265, L272, L347 (none define output shape or exit codes); unchanged by repair-r1; CHK019/CHK020 unchecked at checklist L47-48.
- **propagation_surface**: `SC-004 / SC-006 → update-baseline action implementation + CLI contract guards`

### a1-F010 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F010`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:221` (FR-012(a)), `:217` (FR-011), `:183` (Edge Cases), `:347` (Q3); `checklists/requirements-quality-2026-12-16.md:53` (CHK022)
- **statement**: FR-012(a) requires `G-plan-structure` / `G-implement-structure` rows to point at the reusable baseline invocation but never states the precondition when the baseline file is absent; a missing explicitly-declared `--baseline` file is exit 2 (FR-011/Q3), so an operator row naming the default baseline file would be permanently red for projects without a baseline.
- **evidence**: L221(a), L217, L183, L347 unchanged by repair-r1; `grep -n '基线文件缺失\|文件缺失' requirements.md` → L183, L215, L347; CHK022 unchecked at checklist L53.
- **propagation_surface**: `SC-007 operator wiring → expression-gates.md operator rows + plan/implementation`

### a1-F011 — MEDIUM — ambiguity — STILL-OPEN (residue)
- **id**: `a1-F011`
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:235` (FR-020), `:326` (SC-010); `checklists/requirements-quality-2026-12-16.md:88-89` (CHK039, CHK040)
- **statement**: FR-020's 可复算判据 "守卫/评审抽查；SC-010 可判定" is not mechanically decidable; SC-010's allowed-delta wording "按被编辑源经依赖映射派生，或由守卫测试钉住" is ambiguous (alternative vs conjunctive) and "本特性规格子树证据类" names no path set.
- **evidence**: L235, L326 unchanged by repair-r1; `grep -n '或由守卫测试钉住' requirements.md` → L326 only; CHK039/CHK040 unchecked at checklist L88-89.
- **propagation_surface**: `SC-010 acceptance criterion → closure audit / implement scope-guard`

### a1-F012 — MEDIUM — underspecification — STILL-OPEN (residue)
- **id**: `a1-F012`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:231` (FR-016), `:324` (SC-008); `checklists/requirements-quality-2026-12-16.md:68` (CHK031)
- **statement**: FR-016/SC-008 require "源与镜像两种形态行为一致" / "执行同一 fixture 结果一致" without defining the comparison surface (which JSON fields/artifacts are compared; normalization of timestamps/absolute paths).
- **evidence**: L231, L324 unchanged by repair-r1; SC-008 判据 only names `--check` 输出、`cmp`/投影校验、两形态执行输出; CHK031 unchecked at checklist L68.
- **propagation_surface**: `SC-008 acceptance criterion → mirror-parity guard / plan contracts`

### a1-F013 — MEDIUM — inconsistency — STILL-OPEN (residue)
- **id**: `a1-F013`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/features/129-docs-evidence-gate.md:8,54,70,102`; `.specify/features.md:137` (129 row); `checklists/requirements-quality-2026-12-16.md:7,94`
- **statement**: feature detail and index 129 row record tasks.md as "35 任务行 / 8 相位" (or "8 phases"), whose own enumeration (Setup + Foundational + US1–US6 + Polish) is 9; the in-domain checklist reads "35 任务行 / 9 相位（Phase 1–9）".
- **evidence**: `grep -no '[0-9]* 相位\|[0-9]* phases' .specify/features/129-docs-evidence-gate.md` → L8, L54, L70, L102 all "8"; checklist L7/L94 "9 相位"; 1+1+6+1 = 9; features.md L137 contains "8 相位"; repair-r1 does not touch these files.
- **propagation_surface**: `none` (stage metadata; capped ≤ MEDIUM)

### a1-F014 — LOW — inconsistency — STILL-OPEN (residue)
- **id**: `a1-F014`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:5` (Status), `:27`, `:269` (A-08), `:350` (Q6); `.specify/features.md:137`; `.specify/features/129-docs-evidence-gate.md:6,8,102`; `checklists/requirements-quality-2026-12-16.md:5`
- **statement**: registry and detail record Feature 129 status `Planned`, while requirements.md still carries `**Status**: Draft` (L5) and its Related Feature binding paragraph (L27; also A-08 L269, Q6 L350) reads `Draft` without marking it a dated record.
- **evidence**: `grep -n 'Draft' requirements.md` → L5, L27, L29, L269, L350; `features.md` row L137 Status = `Planned`; detail L6 `**Status**: Planned`; checklist L5 reads Planned; unchanged by repair-r1.
- **propagation_surface**: `none` (metadata text; capped ≤ MEDIUM)

### a1-F015 — LOW — ambiguity — STILL-OPEN (residue)
- **id**: `a1-F015`
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:234` (FR-019), `:239` (显式排除项), `:215` (FR-009); `checklists/requirements-quality-2026-12-16.md:75` (CHK035)
- **statement**: FR-019 and the out-of-scope list forbid a "第二登记/分类数据文件" without carving out the mandated `docs/.speckit/validate-baseline.json` declaration store (which records/classifies violations as known/new), so a literal structure search could read the required store as a non-goal violation.
- **evidence**: `grep -n '分类数据文件' requirements.md` → L234, L239; FR-009 L215 mandates the store; unchanged by repair-r1; CHK035 unchecked at checklist L75. In-domain context: `checklists/requirements.md:42` calls that path a consumer-project runtime data file, not a repo deliverable.
- **propagation_surface**: `none` (wording / scope-audit ambiguity; capped ≤ MEDIUM)

## Round-2 new findings

### r2-a1-F001 — LOW — inconsistency
- **id**: `r2-a1-F001`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:222` (FR-013), `:151` (US5 #3); repaired semantics at `:204` (FR-004), `:221` (FR-012), `:266` (A-05), `:321` (SC-005), `:345` (Q1), `:348` (Q4)
- **statement**: repair-r1 qualified post-commit reading equality with 「同日」 and explicitly allowed the cross-day flip to `as-of-stale` in FR-004 / FR-012 / SC-005 / A-05 / Q1 / Q4, but FR-013 L222 and US5 #3 L151 still state the post-commit rerun "仍退出 0" / "每次门禁退出 0" unconditionally. A cross-day commit whose `as-of` lies in [old baseline, new commit date) passes pre-commit and legitimately reports `as-of-stale` post-commit; read literally those two lines contradict the repaired cross-day rule.
- **evidence**: `grep -n '同日' requirements.md` → L102, L185, L204, L221, L266, L321, L345, L348 only (absent at L151/L222); `sed -n '151p;222p' requirements.md` shows no 同日 qualifier; FR-013's 可复算判据 defers to SC-005 / FR-012 Q4 which carry the same-day condition, so the conflict is wording-level and bounded. Repair diff touches neither L151 nor L222.
- **propagation_surface**: `FR-013 / US5 #3 gate-then-commit wording → SC-005 end-to-end fixture interpretation; resolved by cross-reference to FR-012 Q4 / SC-005`

## Verified-consistent in-domain readings (round 2)

- Structure: requirements.md 351 physical lines (352 under `split('\n')` convention, matching the recorded `validate-requirements.py` reading); 20 FR / 10 SC / 21 Given-When-Then scenarios / 14 Edge Cases / 16 Assumptions / 8 RS rows / 6 Execution Premises / 7 Clarification Q rows — all match both checklists.
- `checklists/requirements.md` fully checked (17 `[x]`, 0 `[ ]`); `checklists/requirements-quality-2026-12-16.md` has 40 unchecked `CHK###` items, tags non-`[Gap]`, 0 `[Gap]` tags in both checklist files.
- Feature linkage: `.specify/features.md` `**Total Features**` = 121 = 121 unique data rows; 129 row Status `Planned` = detail L6 Status `Planned`; Related Feature candidates match registry rows (037 Implemented, 069 Implemented, 077 / 124 / 125 Ready for Review); detail `Related Files` paths (11 distinct) all exist; detail Description/name consistent with index row.
- Repair-r1 same-day wording is consistent across L185 / L204 / L221 / L266 / L321 / L345 / L348; owner-surface carve-out is consistent across L215 / L226 / L243 / L265 / L267 / L271 / L349.
- Minor terminology note (no separate finding): SC-005 L321 writes "新提交 `%cs`" where FR-004/FR-012/A-05/Q1/Q4 write "新内容提交 `%cs`" (context makes the meaning identical).

## Checklist accountability (H pass)

- Unchecked `[Gap]` items in `checklists/*.md`: 0; `unchecked (0) + unraised (0) + undispositioned (0) = 0`.
- The 40 unchecked non-`[Gap]` CHK items remain in the dated append-only checklist; the items whose underlying defects were closed by repair-r1 (CHK010 → `a1-F002`, CHK025 → `a1-F003`) are answered by the repaired requirements text; all other unchecked CHK items map to carried residue findings or plan/tasks/contracts content outside this domain (`cross-domain`).

## Systemic observation

- The repair closed the HIGH owner-surface contradiction and the same-day wording sweep at the flagged loci; the remaining carried cluster is the same requirement-level under-specification cluster identified in round 1 (prose-view stripping, pointer-only normalization, validate baseline schema/lifecycle/output, mirror comparison surface, closed-set claim criterion) plus the two stage-metadata residues (phase count, Draft/Planned status). No cluster-level severity uplift applied.
