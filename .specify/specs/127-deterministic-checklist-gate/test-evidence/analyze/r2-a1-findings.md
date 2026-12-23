# analyze-r2-a1 findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate` / run: `r20261216T075306Z-127a` / package: `analyze-r2-a1`
- round: 2 — full re-read of the entire read domain (no round-1 conclusion inherited)
- read domain (file-disjoint): `requirements.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-16.md`, `.specify/features.md` (127 row + header), `.specify/features/127-deterministic-checklist-gate.md`
- write surface: this file only (no existing file modified)
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
- fast-fail: 未发现异常（无就地修复）
- validator: not applicable (analysis package, not a verifier)
- repair-r1 footprint in domain: commit `c019f41e3` changes 6 lines of `requirements.md` only (`:113`, `:239`, `:258`, `:317`, `:348`, `:355`); no other domain file touched; the 6 edits introduce no in-domain contradiction, but leave the stale premises noted in non-finding observations.

## Severity counts

- total `20`: CRITICAL `0` / HIGH `1` / MEDIUM `14` / LOW `5`

## Findings

### r2-a1-F001
- id: `r2-a1-F001`
- severity: HIGH
- category: inconsistency — scope contradiction
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:211` (FR-002), `:241` (FR-020), `:245` (FR-021), `:262` (Out of Scope), `:264`
- statement: FR-002's closed change-scope allowlist ("变更范围 MUST 限定在：…") does not include `src/specify_cli/__init__.py` or `docs/reference/commands/migrate.md`, which FR-021 mandates editing, nor `scripts/python/run-determination.py` (manifest data edit mandated by FR-020; only "新校验器/lint 引擎（`scripts/python/`）" is listed); FR-002's MUST NOT list also omits `doc-consistency-check.py`, which the explicit Out-of-scope list (:262) declares unchangeable. Two clauses thus classify the same edits into opposite sets.
- evidence: FR-002 allowlist enumerates 7 surfaces without `src/`, `docs/`, or the wrap-up generator source; FR-020 text "在 `scripts/python/run-determination.py` 的 `ARG_MANIFEST[\"determine\"][\"source\"]` 增列 `--feature`"; FR-021 text "`src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 的 `unknown-residue` 行 MUST 同步指向同一修复入口 [[STR-002]]"; :262 lists `doc-consistency-check.py` among "不改既有校验器语义"; checklist CHK038 (:84) flags the scope-closure question.
- propagation_surface: `plan/tasks 变更范围（Expected Artifact Set）与 SC-009 允许集判定（实现门禁）`

### r2-a1-F002
- id: `r2-a1-F002`
- severity: MEDIUM
- category: inconsistency — path/literal drift
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:257` (FR-027) vs `:61`, `:221`, `:252`, `:296`, `:308`, `:335`, `:347`, `:359`, `:365`
- statement: FR-027 names the unique test entry as `.specify/scripts/bash/run-tests.sh`, while the 现状锚点 and every other clause (FR-009, FR-025, A-11, RS-001, EP-006, SC-001, SC-007, SC-007 Source, US7 scenario 3) name `scripts/bash/run-tests.sh`. A "唯一入口" cannot have two path literals; both files exist on disk, so the requirement leaves the canonical path ambiguous.
- evidence: single occurrence of `.specify/scripts/bash/run-tests.sh` at :257 vs 10 occurrences of `scripts/bash/run-tests.sh` at :61/:185/:221/:252/:296/:308/:335/:347/:359/:365 (count via grep).
- propagation_surface: `tasks/implement 的测试调用命令与 SC-007 证据命令`

### r2-a1-F003
- id: `r2-a1-F003`
- severity: MEDIUM
- category: coverage gap / inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:256-257` (FR-026, FR-027), acceptance scenarios `:88-185`, SC `:347-355`; `checklists/requirements.md:32`
- statement: `checklists/requirements.md:32` marks `[x]` the claim "每条 FR 被至少一个 Acceptance Scenario 或 SC 承载", but FR-026 and FR-027 appear in no acceptance-scenario `承载：` list and in no SC `承载：` list (FR-027 is only attached to RS-001; FR-026 only to the no-RS paragraph :322). Their acceptance has no SC-level carrier.
- evidence: program count: 20 `**Given**` scenarios carry 25 FR ids (missing FR-003, FR-026, FR-027; FR-003 is carried by SC-001); SC `承载：` lists cover FR-001..FR-025/028, not FR-026/FR-027; occurrences of FR-026 = lines :256,:322 only; occurrences of FR-027 = lines :257,:308 only; SC lines `:347-355` contain no FR-026/FR-027.
- propagation_surface: `SC 追溯链（requirements → SC → tasks/证据）与 analyze/implement 覆盖核对`

### r2-a1-F004
- id: `r2-a1-F004`
- severity: LOW
- category: inconsistency — count drift in requirements-stage checklist
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25-26`; `requirements.md:88-185`, `:189-202`; `checklists/requirements-quality-2026-12-16.md:6`
- statement: the requirements-stage checklist records "7 个用户故事共 18 条 Given/When/Then" and "13 类边界情形（…含…仓库根不可解析降级）", while requirements.md contains 20 Given/When/Then scenarios and 12 Edge Cases bullets; the standalone checklist reads "12 条 Edge Cases". The 13-name list splits the single `file:line` bullet (:195 contains the "仓库根无法推导" clause), so the two checklists disagree on counts.
- evidence: `grep -c '\*\*Given\*\*' requirements.md` = 20 (US1 2 / US2 5 / US3 4 / US4 2 / US5 3 / US6 1 / US7 3); Edge Cases bullets between :189 and :202 = 12; both figures were already 20/12 at the creation commit `4f3d4bfd0` (not introduced by clarify/repair).
- propagation_surface: none

### r2-a1-F005
- id: `r2-a1-F005`
- severity: LOW
- category: inconsistency — stale pre-clarify decision in requirements-stage checklist
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:44` vs `:46`; `requirements.md:225` (FR-010), `:288` (A-03)
- statement: the Notes line still records "缺省裁决（A-01…A-15，clarify 可推翻）… lint 载体同族拆分由 plan 裁定", but the clarify decision recorded in the same file (:46) and FR-010/A-03 settles a single engine with `--lint <rule|all>` mode and "不新建兄弟脚本"; the line was not updated when clarify edited this file.
- evidence: line :44 quote; line :46 quote ("载体 = 单一引擎 `validate-checklist.py` + `--lint <rule>`（或 `all`） 模式"); FR-010 (:225) "单一模块承载校验器与 lint，闭合常量同源；不新建兄弟脚本"; A-03 (:288) "clarify 已裁定".
- propagation_surface: none

### r2-a1-F006
- id: `r2-a1-F006`
- severity: LOW
- category: inconsistency — Shared Strings registry / citation bookkeeping
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:373-378`, `:380`, `:229` (FR-014), `:235` (FR-017)
- statement: the Shared Strings `Consumed by` column omits requirement-level consumers that literally cite the tokens: STR-001 omits FR-010 (:225), SC-002 (:348), SC-004 (:350); STR-002 omits SC-007 (:353); STR-003 omits SC-005 (:351); STR-006 omits FR-017 (:235). Separately, FR-014 (:229) and FR-017 (:235) hand-copy `scripts/python/validate-checklist.py` instead of `[[STR-001]]`, violating the Citation convention (:380 "不再手抄字面量").
- evidence: line lists of `[[STR-NNN]]` tokens in requirements.md; table rows :373-378; literal hits of `scripts/python/validate-checklist.py` at :229 and :235 (the other FR-line occurrences use `[[STR-001]]` or the runtime `.specify/` path form).
- propagation_surface: none

### r2-a1-F007
- id: `r2-a1-F007`
- severity: MEDIUM
- category: underspecification / owner-pointer inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014) vs `:226` (FR-011), Clarifications `:395`
- statement: FR-011 defines two closed vocabularies — the quantifier phrase set ("闭含量词短语集") and the condition-leader set ("闭含条件引导词") — and a subject-extraction rule keyed on "首助动词"; FR-014's enumeration of closed vocabularies whose unique machine-readable definition point is an engine module constant names only `FORBIDDEN_LEADING`/`TRACE_MARKERS`/`MODAL_VERBS`/`CREDENTIAL_TERMS`/`CHANNEL_TERMS`, and the clarify answer (:395) repeats that same list. No constant name/owner is assigned to the quantifier/condition (or question-auxiliary) sets at requirement level.
- evidence: FR-014 text lists 5 vocabularies; FR-011 text introduces the two extra closed sets inline without constant identifiers; `grep` for `QUANTIFIERS`/`CONDITION_LEADERS`/`QUESTION_AUXILIARIES` in requirements.md = 0 hits; checklist CHK011 (:33) notes extra constant names exist only outside this domain (cross-domain: contract C-15).
- propagation_surface: `engine constants + checklist-methodology owner page + lint tests`

### r2-a1-F008
- id: `r2-a1-F008`
- severity: MEDIUM
- category: ambiguity — `--lint` mode composition
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:225` (FR-010), `:395` (Clarifications Q6)
- statement: FR-010 states only "不带 `--lint` 时仅运行四项结构检查"; it never states whether `--lint <RULES>` runs only the selected lint rule(s) or also the four structural checks. `status`/`checks`/`findings` composition and exit-code aggregation for `--lint` are therefore underdetermined.
- evidence: FR-010 and Clarification :395 quote the "不带 `--lint` 时仅跑结构检查" clause only; no Edge Case or SC sentence defines the with-`--lint` check set; CHK006 (:25) raises the related exit/JSON pointer question.
- propagation_surface: `engine CLI behavior + SC-002 lint tests`

### r2-a1-F009
- id: `r2-a1-F009`
- severity: MEDIUM
- category: ambiguity / underspecification — JSON payload & exit-2 contract
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:216` (FR-004), `:239` (FR-018), `:395`
- statement: FR-004's `--json` schema leaves the input-error path undefined: `status` is closed to `ok`/`error`/`degraded` (no input-error value), and it does not say whether exit-code-2 cases (missing/unreadable/non-UTF-8 checklist, 0 items, unparseable requirements) emit JSON, stderr text, or nothing; `errors`/`warnings` types (counts vs arrays) and the `findings.severity` domain are also unspecified. FR-018 nevertheless requires "把该次 `--json` 输出写入 … checklist-validator-<checklist-stem>.json", leaving the exit-2 evidence file undefined.
- evidence: FR-004 lines :216 (status enum, top-level keys), FR-018 :239, Clarification :395 (same enum); Edge Cases :191/:193 define exit 2 only; CHK006 (:25) notes the same gap.
- propagation_surface: `engine CLI + create-checklist evidence contract + SC-001/SC-004`

### r2-a1-F010
- id: `r2-a1-F010`
- severity: MEDIUM
- category: ambiguity / underspecification — soft-cap rule decidability
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016), `:198` (Edge Cases), `:271` (Key Entities)
- statement: (a) FR-016 says a checklist with a non-empty `**Overflow**:` declaration "允许且不产生 finding", which read literally suspends structural findings (FR-005…FR-008) as well; the intended scope (only suppress the soft-cap finding?) is not stated. (b) "头部 meta 块" — the location constraint for the declaration — is used throughout (FR-015/016, Edge Cases, Key Entities) but never defined in requirements (boundary such as "before the first `##` heading" appears only outside this domain per CHK013). (c) "理由与覆盖映射" has no checkable shape (non-empty? mapping format?).
- evidence: FR-016 quote; occurrences of "头部 meta 块" at :51/:198/:233/:234/:271/:290 with no definition (grep "首个 `##`" = 0 hits in requirements.md); checklist CHK013/CHK014 (:38-39) raise exactly (a)/(b)/(c).
- propagation_surface: `validator soft-cap check + SC-003 acceptance evidence`

### r2-a1-F011
- id: `r2-a1-F011`
- severity: MEDIUM
- category: underspecification / coverage gap (raised from unchecked `[Gap]` CHK017)
- artifact: `checklists/requirements-quality-2026-12-16.md:45` (CHK017), `.specify/specs/127-deterministic-checklist-gate/requirements.md:233` (FR-015), `:349` (SC-003), `:134`
- statement: FR-015/SC-003 require "由模板生成的最小 checklist MUST 首跑 exit 0" and mutation probes to fail `reader-declaration-missing`, but neither requirement defines what that minimal checklist consists of (required sections, item count, whether example items are included), nor the accepted syntax variants (leading whitespace / full-width colon) for the mutation probes; the corpus is therefore not reproducible.
- evidence: FR-015 (:233) and SC-003 (:349) quotes; US4 Independent Test (:134) uses the phrase without a definition; CHK017 is an unchecked `[Gap]` item with no disposition marker.
- propagation_surface: `tests/contract/test_checklist_gate.py 与 SC-003 evidence`

### r2-a1-F012
- id: `r2-a1-F012`
- severity: MEDIUM
- category: underspecification / coverage gap (raised from unchecked `[Gap]` CHK028)
- artifact: `checklists/requirements-quality-2026-12-16.md:65` (CHK028), `.specify/specs/127-deterministic-checklist-gate/requirements.md:251` (FR-024), `:352` (SC-006)
- statement: FR-024/SC-006 require a fresh `specify init` fixture to receive the updated template/methodology/validator, but the fixture composition is undefined — agent/platform/script-shell selection, temp-root and cleanup, and the byte-wise acceptance objects are not specified; FR-024 does state "不改 init 代码语义", but not the fixture contract.
- evidence: FR-024 (:251) quote; SC-006 (:352) quote; CHK028 is an unchecked `[Gap]` item with no disposition marker.
- propagation_surface: `SC-006 fresh-init fixture test 与 evidence`

### r2-a1-F013
- id: `r2-a1-F013`
- severity: MEDIUM
- category: underspecification — open-ended pinned-test set
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252` (FR-025), `:353` (SC-007); `checklists/requirements-quality-2026-12-16.md:71` (CHK031)
- statement: FR-025 says affected existing pinned tests "至少含" and lists five entries/globs, not a closed set; the non-regression duty "同趟更新（不削弱断言）" therefore has no enumerable scope at requirement level. CHK031 records that the plan-side count is 7 affected test files and that one file (`test_expression_compatibility.py`) is absent from FR-025's list.
- evidence: FR-025 quote "至少含…"; list at :252 contains `test_compile_propagation_order.py`, `test_feedback_step_reference_form.py`, `test_docs_step_injection.py`, `test_review_p1_recheck_waiver.py`, `tests/integration/test_store_layout_migration_*`; CHK031 (:71) text.
- propagation_surface: `SC-007 acceptance evidence 与既有守卫更新范围`

### r2-a1-F014
- id: `r2-a1-F014`
- severity: MEDIUM
- category: underspecification / measurability — unnamed frozen baseline
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:353` (SC-007), `:365` (SC-007 Source); `checklists/requirements-quality-2026-12-16.md:72` (CHK032)
- statement: SC-007's criterion "定向/相关套件相对冻结基线失败名 `comm -13` 为空" cites a frozen baseline without naming its file path, freeze timing, or owner in requirements/SC (CHK032); the acceptance reading is not reproducible from the spec alone.
- evidence: SC-007 (:353) quote; SC-007 Source (:365) says "相对冻结基线的失败名 `comm -13` 比较读数" with no path; CHK032 (:72) text.
- propagation_surface: `SC-007 acceptance evidence（baseline 比较读数）`

### r2-a1-F015
- id: `r2-a1-F015`
- severity: MEDIUM
- category: inconsistency — feature detail retains pre-clarify statements
- artifact: `.specify/features/127-deterministic-checklist-gate.md:24`, `:25`, `:27`, `:53`, `:55` vs `requirements.md:215` (FR-003), `:225` (FR-010), `:229` (FR-014), `:240` (FR-019)
- statement: the Requirements-stage summary and Key Changes in the feature detail still assert pre-clarify positions that contradict the clarified requirements: validator path "（候选路径）" (:24) vs FR-003 "clarify 已裁定，不再作候选"; lint "落 `scripts/python/` 同族引擎/模块，规则与闭合词汇由 checklist-methodology 单一定义点拥有" (:25) and "closed vocabularies … owned by checklist-methodology" (:53) vs FR-010 single engine `--lint` mode / no sibling script and FR-014 engine module constants as the unique machine-readable definition point (methodology only references by path+constant); boundary "默认划界…如需纳入须记录决策与证据" (:27) and "default: `pre-analyze --stage` unchanged" (:55) vs FR-019 "本条即 clarify 裁定，不再留待 plan 二选一" and "不纳入 checklist".
- evidence: quoted detail lines vs FR-003/FR-010/FR-014/FR-019 texts; detail was last touched by the tasks commit (`d7de991cb`), not by clarify/repair-r1 (git log).
- propagation_surface: none

### r2-a1-F016
- id: `r2-a1-F016`
- severity: LOW
- category: inconsistency — feature detail Related Files evidence list stale
- artifact: `.specify/features/127-deterministic-checklist-gate.md:81` vs `:67-68`; `checklists/requirements-quality-2026-12-16.md:93-99`
- statement: the `Related Files` Evidence line enumerates only 9 requirements/clarify-era files but omits evidence files referenced elsewhere in the same detail (plan-gates.txt, plan-audit.md, plan.jsonl, tasks-gates.txt, tasks-premises-2026-12-16.txt, tasks.jsonl) and checklist-stage evidence (checklist-gates.txt, checklist-spec-readings.txt, checklist-selfcheck.txt, checklist.jsonl) that exist in `test-evidence/`.
- evidence: detail :81 quote; detail :67-68 references `test-evidence/plan-gates.txt`/`plan-audit.md`/`plan.jsonl`/`tasks-gates.txt`/`tasks-premises-2026-12-16.txt`/`tasks.jsonl`; checklist lines :93-99 name `checklist-gates.txt`/`checklist-spec-readings.txt`/`checklist-selfcheck.txt`; `ls test-evidence/` shows those files.
- propagation_surface: none

### r2-a1-F017
- id: `r2-a1-F017`
- severity: MEDIUM
- category: underspecification — verbatim criterion lacks durable referent / comparison window
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210` (FR-001), `:354` (SC-008), `:10-14` (`**Input**`); `checklists/requirements-quality-2026-12-16.md:17-18` (CHK001/CHK002)
- statement: FR-001/SC-008 define "五段引文与派发简报 §1.1/§1.2 逐字符相等" as a recomputable criterion, but the canonical referent is the dispatch brief (recorded by CHK001 as living under the sanctioned temporary root `.specify/.tmp/sdd-loop/tmp/...`); requirements/SC record no persistent copy or fingerprint for recomputation, and do not define the comparison window (whether the `**Input**: User description:` prefix, quotes, trailing punctuation, and leading/trailing whitespace are inside the compared characters).
- evidence: FR-001 (:210) and SC-008 (:354) quotes; `**Input**` lines :10-14 (5 lines); CHK001 (:17) path statement; CHK002 (:18) window question.
- propagation_surface: `SC-008 acceptance evidence（verbatim-check.txt 可复算性）`

### r2-a1-F018
- id: `r2-a1-F018`
- severity: MEDIUM
- category: ambiguity — trace-anchor grammar / resolution target
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218` (FR-006), `:226` (FR-011); `checklists/requirements-quality-2026-12-16.md:30` (CHK008), `:88-89` (CHK039/CHK040)
- statement: FR-006 enumerates trace elements loosely ("`[Req §...]`、`FR-nnn`、`SC-nnn`、验收场景/US `US-n`、Edge Case、契约条款锚 `C-nnn`") and says each cited "FR/SC/§/US/契约锚 MUST 解析到需求定义或章节" without defining the anchor grammar (case/whitespace/boundary rules) or what a `§` anchor resolves to. The project's own quality checklist uses `Req §EP-006`, `Req §A-05`, `Req §Execution Premises` (:88-89), which are neither FR/SC definitions nor section headings named in the § form, so the deterministic resolution predicate is not pinned.
- evidence: FR-006 (:218) quote; CHK008 (:30) lists the unresolved forms; CHK039 :88 and CHK040 :89 show `Req §EP-006`/`Req §A-05`; all 120 `Req §…` anchors reference existing ids/sections except placeholder `…`/`...`` (program check).
- propagation_surface: `validator traceability check + SC-001/SC-002 acceptance`

### r2-a1-F019
- id: `r2-a1-F019`
- severity: MEDIUM
- category: ambiguity — checklist-validator evidence file contract
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239` (FR-018), `:240` (FR-019), `:350` (SC-004); `checklists/requirements-quality-2026-12-16.md:51-52` (CHK020/CHK021)
- statement: the evidence path placeholder is written three ways — `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json` (FR-018) vs `test-evidence/checklist-validator-<stem>.json` (FR-019) vs `<stem>` (SC-004) — with no definition whether `<stem>` is the full dated filename stem or the date-stripped topic; FR-018 requires the `--json` output be written to that file for the run, but does not state whether exit-1 reruns / exit-2 stop still write it (nor whether an unfixable requirements-side error breaks the "重跑至退出 0" loop).
- evidence: the three placeholder forms at :239/:240/:350; CHK020 (:51) and CHK021 (:52) texts.
- propagation_surface: `create-checklist evidence contract + guard tests`

### r2-a1-F020
- id: `r2-a1-F020`
- severity: LOW
- category: ambiguity — FR-027 stage_base temporal scope
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:257` (FR-027); `.specify/features/127-deterministic-checklist-gate.md:89-91`; `checklists/requirements-quality-2026-12-16.md:89` (CHK040)
- statement: FR-027 pins `stage_base=3152eaa216f281b881e5df14ca68180fac3e142c` and the six E3 fields as a MUST with "本阶段" but without stating it is requirements-stage-only; later stages actually recorded different `stage_base` values (clarify 518ed1349, plan ab0cf3a9e, tasks a0f2403d5). Whether FR-027 binds only the requirements stage or fixes one base for all stages is not explicit.
- evidence: FR-027 (:257) quote; detail Status Tracking :89-91 stage_base values; CHK040 (:89) question.
- propagation_surface: none

## H — checklist accountability

- `checklists/requirements.md`: all 24 checklist lines are `- [x]`; 0 unchecked items, 0 unchecked `[Gap]` items.
- `checklists/requirements-quality-2026-12-16.md`: 40 items, `CHK001..CHK040` contiguous/unique, 0 checked / 40 unchecked; unchecked `[Gap]` items = 2: `CHK017` (:45) → raised as `r2-a1-F011`; `CHK028` (:65) → raised as `r2-a1-F012`.
- count: unchecked `[Gap]` 2 = raised 2 + unraised 0 + undispositioned 0 ⇒ `unchecked + unraised + undispositioned = 0`.

## Coverage & linkage summary (verified, reproducible)

- `validate-requirements.py requirements.md` → `status: ok`; 402 lines / 37 definition rows / 6 shared strings; `id-contiguous` `doc-order` `ref-resolvable` `marker-count` `dup-id` `path-marker` all pass; 0 error / 0 warning.
- `doc-consistency-check.py --faces reader` on all 5 domain docs → `reader=pass`, 0 findings, rc 0 (both checklists, requirements.md, feature detail, features.md).
- Requirements inventory: 28 FR (FR-001…028) / 9 SC (final 4, supporting 5) / 7 user stories / 20 Given-When-Then scenarios / 12 Edge Cases / 15 assumptions / 13 RS rows / 8 EP rows / 11 Clarification Q lines (6 + 5) / 6 Shared Strings.
- Traceability: 9/9 SC carried by acceptance scenarios; SC `承载：` lists cover 26/28 FR (missing FR-026, FR-027 → r2-a1-F003); RS rows cover 24/28 FR, remaining FR-001/002/026/028 listed in the no-RS paragraph with reasons (consistent, no FR orphaned from both lists); all RS FR/EP refs valid; no invalid EP ids.
- Quality checklist structure: 40/40 items carry a trace anchor (`[Req §…]` / `[C-…]`); 40/40 carry dimension tags; direct refs cover 28/28 FR, 9/9 SC, 42/42 C (`C-01…C-42`); zero forbidden leading words; all items are questions. Quality checklist Notes readings for requirements-side counts (28 FR / 9 SC / 7 stories / 12 edge / 15 A / 13 RS / 8 EP / 11 Q / 6 STR) match actuals.
- Feature linkage: requirements.md Feature ID `127` / name `Deterministic Checklist Gate（确定性 checklist 校验门）` matches `.specify/features.md:137` and detail :3-4; both carriers Status `Planned` (detail Status Tracking ends at tasks → Planned); `**Total Features**: 121` = 121 data rows; both carriers' Last Updated summaries agree (requirements/clarify/plan/tasks entries); all referenced domain-relative paths exist.
- Do-not-flag / not adjudicated: constitution alignment not judged (constitution outside read domain); cross-domain observations only — (1) plan/contracts `C-15` reportedly hold the missing lint constant names (CHK011 text); (2) neither registry carrier records the checklist stage — whether the stage-recording duty requires it is owned by `feature-integration.md` (outside read domain), while the checklist file itself states pre-implement checklist does not edit the registry carriers; (3) repair-r1 changes to FR-018/FR-028/SC-002/SC-009 resolved the premises of checklist items CHK019/CHK034 but the dated checklist was not rewritten by design; (4) requirements.md retains `**Status**: Draft` while both feature carriers read `Planned` — whether the spec header status is meant to track feature status is not stated in the read domain.
