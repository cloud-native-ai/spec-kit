# analyze-r4-a1 findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-r4-a1` (analyze round 4, bounded read-only)
- analyzed domain: `.specify/specs/127-deterministic-checklist-gate/requirements.md`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md`; `.specify/features.md` (127 row); `.specify/features/127-deterministic-checklist-gate.md`
- write surface: this file only (no artifact modified)
- recomputed read-only readings:
  - `python3 .specify/scripts/python/validate-requirements.py .specify/specs/127-deterministic-checklist-gate/requirements.md` → `status: ok`, `scanned: 402 lines, 37 definition rows, 6 shared strings`, `0 error(s), 0 warning(s)`, rc 0 (matches quoted readings)
  - `python3 .specify/scripts/python/doc-consistency-check.py --faces reader --path .../checklists/requirements-quality-2026-12-16.md` → `reader=pass`, 0 findings, rc 0
  - `doc-consistency-check.py --faces reader --path .../checklists/requirements.md` → `reader=pass`, 0 findings, rc 0
  - independent counts: 7 user stories; 20 `Given` acceptance-scenario lines (lines 88–89, 103–107, 121–124, 138–139, 153–155, 169, 183–185); 12 Edge Cases bullets (lines 191–202); FR-001…FR-028; SC-001…SC-009; A-01…A-15; RS-001…RS-013; EP-001…EP-008; 11 Q lines (6+5); quality checklist CHK001…CHK040 with 40/40 anchors/dimensions; `[Gap]`-tagged unchecked items = CHK017, CHK028
  - `features.md` 127 row (line 137): 7 columns, Status `Planned`; detail file Status `Planned`; registry data rows 121, last ID 127; `**Total Features**: 121`

---

### r4-a1-F001
- id: r4-a1-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016), `:198` (Edge Cases — soft cap 边界), `:349` (SC-003), `:290` (A-05)
- statement: FR-016/Edge Cases/SC-003/A-05 state without scope qualifier that a >40-item checklist carrying a non-empty `**Overflow**:` declaration is "允许且不产生 finding" / "判过且无 finding" / "判过". The same checklist object is still subject to FR-005…FR-008 error findings and FR-004's exit-1 rule (`1 = 至少一个 error`, line 216), so the two clauses impose mutually exclusive outcomes on the same object; the no-finding/pass claim is not restricted to the `soft-cap-overflow-undeclared` warning / soft-cap dimension.
- evidence: L234 "带该声明的超限 checklist 允许且不产生 finding"; L198 "…判过且无 finding"; L349 "41+ 带 [[STR-006]] 溢出声明判过"; L290 "…方允许；无声明超限报 `soft-cap-overflow-undeclared` warning"; contrast L216 exit-code semantics and L217–L220 MUST-report rules for `chk-contiguous`/`traceability`/`forbidden-leading`/`file-line`.
- propagation_surface: `plan → contracts (check-rules / soft-cap) → tasks → validate-checklist.py verdict & SC-003 acceptance fixtures`

### r4-a1-F002
- id: r4-a1-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25-26`
- statement: The requirements-stage self-check records "7 个用户故事共 18 条 Given/When/Then" and "13 类边界情形"; the current `requirements.md` contains 20 Given/When/Then scenarios and 12 Edge Case bullets, and the dated quality checklist records 12 Edge Cases. Both counts are stale/wrong, and the two checklists disagree on the Edge Case count.
- evidence: `grep -cE '^[0-9]+\. \*\*Given\*\*' requirements.md` → 20 (per-US: 2+5+4+2+3+1+3); bullets in `### Edge Cases` (L191–L202) → 12; quality checklist L6 and L95 record "12 条 Edge Cases"; checklist L25/L26 quote 18/13.
- propagation_surface: `none` (frozen requirements-stage checklist summary; no downstream artifact inherits the counts; capped at MEDIUM)

### r4-a1-F003
- id: r4-a1-F003
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:216` (FR-004); `:395` (Clarifications Q1)
- statement: FR-004's default `--requirements` derivation says "位于 `checklists/` 时取其上两级 `requirements.md`" without naming the base of "上两级": two levels up from the checklist file resolves to `<spec-dir>/requirements.md`, while two levels up from the `checklists/` directory resolves to `.specify/specs/requirements.md`. The Clarifications restatement "缺省从 checklist 所在 spec 目录推导" also leaves the base unspecified, so the deterministic path rule cannot be uniquely implemented from requirements.
- evidence: L216 quote; `grep -n '上两级' requirements.md` → only L216; L395 restates without base.
- propagation_surface: `plan → contracts (validator interface / path derivation) → tasks → validate-checklist.py path resolution and tests`

### r4-a1-F004
- id: r4-a1-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:217` (FR-005), `:192` (Edge Cases — CHK 编号形态)
- statement: FR-005 recognizes only `- [ ] CHK###` / `- [x] CHK###` and `Edge Cases` list malformed forms, but neither defines (a) whether lines inside fenced code blocks are excluded from CHK item recognition, (b) whether uppercase `- [X] CHK###` is accepted or malformed, or (c) whether malformed CHK-like rows count as items for `scanned.items` and the 0-item exit-2 boundary. Different readings produce different exit codes (0/1/2) for the same input.
- evidence: L217/L192 quotes; `grep -nE '围栏|代码块|\[X\]|大写' requirements.md` shows fenced-code mentions only in reader/lint clauses (L138, L196–L197, L233, L291) and no `- [X]` rule; quality checklist CHK007 (L29) raises the same open points.
- propagation_surface: `plan → contracts (check-rules) → tasks → validator parser/fixtures`

### r4-a1-F005
- id: r4-a1-F005
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:134`, `:233` (FR-015), `:349` (SC-003), `:361`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:45` (CHK017 `[Gap]`)
- statement: FR-015/SC-003 make "由模板生成的最小 checklist" the acceptance and mutation-probe object, but requirements never define the minimal checklist's required sections, item count, or whether sample items are included. The unchecked `[Gap]` item CHK017 has no disposition, and the SC-003 verification fixture is not objectively constructible from the spec alone.
- evidence: occurrences of "最小 checklist" only at L134, L233, L349, L361 (plus CHK017 L45); no definition clause; quality checklist marks CHK017 `[Gap, Measurability, …]` and unchecked.
- propagation_surface: `SC-003 acceptance fixture → plan → tasks/tests`

### r4-a1-F006
- id: r4-a1-F006
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:251` (FR-024), `:352` (SC-006); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:65` (CHK028 `[Gap]`)
- statement: FR-024/SC-006 require fresh `specify init` fixture verification but do not define the fixture composition (agent/platform/script shell/temp root/cleanup). CHK028's other sub-question (no init engine semantic change, `copy_tree_with_rewrite` path) is answered by FR-024, but the fixture-composition gap remains and the unchecked `[Gap]` item has no disposition.
- evidence: L251 quote; CHK028 L65 `[Gap, Dependency, …]` unchecked; no fixture-composition text in FR-024/SC-006.
- propagation_surface: `plan → task fixtures (FR-024 / SC-006 verification)`

### r4-a1-F007
- id: r4-a1-F007
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:10-14` (**Input** lines), `:210` (FR-001), `:354` (SC-008); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:18` (CHK002)
- statement: FR-001/SC-008 require "五段引文与派发简报 §1 逐字符相等", but do not define the compared character window for the five differently prefixed `**Input**` lines (`**Input**: User description: "…"` at L10 vs `**Input (backlog 行 …, verbatim)**: "…"` at L11–L14): whether labels, quotation marks, trailing punctuation, and leading/trailing whitespace are inside the comparison is left to convention, and quote-boundary parsing for embedded `|`/backticks is unspecified.
- evidence: L10–L14 quotes; `grep -n '逐字符' requirements.md` → L88, L210, L354, L391, none defining the payload window; quality checklist CHK002 L18 asks the same.
- propagation_surface: `SC-008 evidence (test-evidence/verbatim-check.txt) verification`

### r4-a1-F008
- id: r4-a1-F008
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210` (FR-001), `:354` (SC-008), `:286` (A-01); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:17` (CHK001)
- statement: The canonical reference for the "可复算判据" is dispatch brief §1.1/§1.2, which CHK001 locates in the sanctioned temporary root `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md`; requirements declares no persistent copy or fingerprint (hash/character-count digest) of the five source paragraphs inside the artifact or its evidence contract, so after temp-root cleanup the comparison is not re-executable from in-repo material.
- evidence: L210/L354/L286 quote "简报 §1"; no digest/hash/fingerprint declaration in requirements.md; CHK001 L17 identifies the temporary-root path.
- propagation_surface: `SC-008 re-verification evidence`

### r4-a1-F009
- id: r4-a1-F009
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:256-257` (FR-026, FR-027), `:347-355` (SC-001…SC-009), `:88-185` (User Scenarios); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:32`
- statement: FR-026 and FR-027 are carried by no Acceptance Scenario and appear in no SC's `承载：` list, while the requirements-stage checklist states "每条 FR 被至少一个 Acceptance Scenario 或 SC 承载". The requirement→success-criterion→evidence chain is missing for two normative FRs.
- evidence: FR-id mapping of acceptance scenarios (L88–L185) and SC carrier lists (L347–L355) leaves exactly FR-026 and FR-027 uncovered (`FR-026` appears only L256/L322; `FR-027` only L257/L308); checklist L32 claims full coverage.
- propagation_surface: `SC coverage mapping → plan → tasks / verification evidence`

### r4-a1-F010
- id: r4-a1-F010
- severity: MEDIUM
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014), `:218` (FR-006), `:226` (FR-011), `:227` (FR-012), `:228` (FR-013), `:194`, `:198`, `:290`, `:396`
- statement: FR-014 declares engine module constants the "唯一机器可读定义点（单一常量单一集合，不设第二份副本）" and forbids methodology page/template/skill/command template from restating vocabularies/thresholds, yet requirements itself repeats the full closed vocabularies and thresholds in FR-006/FR-011/FR-012/FR-013, Edge Cases, A-05, and Clarifications. No clause states whether the requirements narrative is a permitted normative source or a forbidden second copy, leaving "不设第二份副本" in tension with the file's own enumerations and exposed to drift across copies.
- evidence: identical enumeration e.g. FR-011 quantifier list (21 terms) repeated L396; FR-012 modal tiers repeated L396; thresholds `TRACEABILITY_FLOOR_PERCENT = 80` / `SOFT_CAP_ITEMS = 40` at L229, L234, L198, L290; `grep` shows the same closed sets in ≥2 places each.
- propagation_surface: `plan → contracts → checklist-methodology owner / engine constants → guard tests`

### r4-a1-F011
- id: r4-a1-F011
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016), `:201` (Edge Cases — 既有历史), `:299` (A-14), `:264` (Out of Scope)
- statement: The normative claims "历史已落盘 dated checklist 不被回扫" and "新规则只作用于新生成/新校验的 checklist" have no identifiable enforcement or scope predicate: FR-004/FR-010 define no input flag, path rule, or metadata check distinguishing historical dated checklists from new ones, so the validator's behavior when invoked on an existing dated checklist (skip / exempt / report) is undefined.
- evidence: L234/L201/L299/L264 quotes; FR-004 L216 and FR-010 L225 enumerate the interface parameters with no historical/exclude option or recognition rule.
- propagation_surface: `plan → contracts (validator input semantics) → tasks / validator tests`

### r4-a1-F012
- id: r4-a1-F012
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:198`, `:234`, `:290`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:39` (CHK014)
- statement: The overflow declaration content "理由与覆盖映射" has no verifiable format: FR-016 requires a non-empty `**Overflow**:` declaration on 41+ items but does not say whether the validator checks only non-emptiness or validates the coverage-mapping grammar; the boundary rule "不设第二数字硬顶（扩张以声明中的覆盖映射为界）" names neither program nor reviewer as adjudicator.
- evidence: `grep -n '覆盖映射' requirements.md` → L198, L234, L290 only, all without format/owner detail; quality checklist CHK014 L39 raises the same.
- propagation_surface: `plan → checklist-methodology owner (overflow syntax) → validator soft-cap check / tests`

### r4-a1-F013
- id: r4-a1-F013
- severity: LOW
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:380` (Citation convention), `:373-378` (Shared Strings table); FR/SC references at `:211`, `:229`, `:233`, `:234`, `:235`, `:239`, `:240`, `:241`, `:252`, `:350`, `:351`, `:353`
- statement: (a) The Citation convention "FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量" is violated by FR/SC lines that hand-copy shared-string literals (FR-002/FR-014/FR-017/FR-025/SC-007 copy a literal without `[[STR-NNN]]`; FR-015/FR-016/FR-018/FR-019/FR-020/SC-004/SC-005 copy the literal alongside the token). (b) The Shared Strings `Consumed by` column omits actual FR/SC consumers: STR-001 declared `FR-003, FR-018, FR-019, SC-001` but also appears in FR-010, SC-002, SC-004; STR-002 declared `FR-021, SC-005` but also FR-025, SC-007; STR-003 declared `FR-020, SC-004` but also SC-005; STR-006 declared `FR-016, SC-003` but also FR-017.
- evidence: programmatic scan of `[[STR-NNN]]` occurrences in `^- \*\*(FR|SC)-` lines gives the actual consumer sets above, differing from table L373–L378; literal scan finds shared-string values in the listed FR/SC lines; convention quote L380.
- propagation_surface: `none` (documentation traceability index only; no downstream behavioral artifact inherits; LOW)

### r4-a1-F014
- id: r4-a1-F014
- severity: LOW
- category: feature-linkage
- artifact: `.specify/features/127-deterministic-checklist-gate.md:80-81`; contrast `:67-68`, `:91`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:93-102`
- statement: Feature detail `Related Files` lists only the requirements-stage quality checklist (`checklists/requirements.md`) and requirements/clarify evidence files, omitting the dated quality checklist `checklists/requirements-quality-2026-12-16.md` and the plan/tasks/checklist evidence files that the same detail file's Implementation Notes/Status Tracking and the quality checklist rely on. Feature-registry metadata is stale after plan/tasks/checklist stages even though `Last Updated` records those stages.
- evidence: L80–L81 list 9 evidence files and one checklist; L67–L68 mention plan/tasks gate evidence (`plan-gates.txt`/`tasks-gates.txt`/`coverage-accounting.txt`); quality checklist L93–L96 reference `checklist-gates.txt`/`checklist-spec-readings.txt`/`checklist-selfcheck.txt`.
- propagation_surface: `none` (feature registry documentation metadata; capped at MEDIUM; LOW)

### r4-a1-F015
- id: r4-a1-F015
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252` (FR-025), `:353` (SC-007); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:71` (CHK031)
- statement: FR-025's affected pinned-test set is open ("至少含") and lists 5 single file names plus a glob `tests/integration/test_store_layout_migration_*` without cardinality; SC-007 requires all affected pinned tests be updated without weakening assertions, but the exact affected set is not closed or recomputable from requirements. The quality checklist CHK031 records that the plan counts 7 affected test files while flagging an omitted file, showing the open wording can let a pinned test escape.
- evidence: L252 quote "至少含", 5 names + glob; L353 "受影响的既有钉值测试同趟更新且断言未被削弱"; CHK031 L71 text.
- propagation_surface: `plan → task test updates → SC-007 verification`

### r4-a1-F016
- id: r4-a1-F016
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218` (FR-006), `:219` (FR-007), `:193-194` (Edge Cases); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:30-31` (CHK008/CHK009)
- statement: Trace-element grammar is not closed: FR-006 lists "需求锚（`[Req §...]`、`FR-nnn`、`SC-nnn`、验收场景/US `US-n`、Edge Case、契约条款锚 `C-nnn` 之一）" without exact token syntax/case/whitespace boundaries for "验收场景"/"Edge Case"/US forms; FR-007 and Edge Cases define "首个词" for forbidden-leading but do not state handling of leading Markdown emphasis or inline code (e.g. `**Verify**`, `` `Verify` ``) or punctuation/whitespace skipping. A deterministic parser cannot be independently implemented from requirements alone.
- evidence: L218/L219/L193–L194 quotes; no exact grammar or emphasis-handling clause in requirements; quality checklist CHK008 L30 and CHK009 L31 request the same boundaries.
- propagation_surface: `plan → contracts (check-rules) → engine parser/fixtures`

### r4-a1-F017
- id: r4-a1-F017
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:54`, `:69`, `:233` (FR-015), `:349` (SC-003); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:46` (CHK018)
- statement: Requirements names both checklist-stage blocking operators (`G-checklist-reader` and `G-checklist-duplicate`) in its anchor/rule sections, but FR-015/SC-003 only require passing `G-checklist-reader`; `G-checklist-duplicate` is neither covered by an FR/SC acceptance criterion nor explicitly excluded from scope, leaving whether the template-derived / new checklist must satisfy the second blocking gate unanswered.
- evidence: L54/L69 name both operators; `grep -n 'G-checklist' requirements.md` shows `G-checklist-duplicate` only at L54/L69 and absent from FR/SC sections; FR-015 L233 / SC-003 L349 mention only `G-checklist-reader`; CHK018 L46 raises the gap.
- propagation_surface: `plan → contracts / SC-003 acceptance → tasks / verification`
