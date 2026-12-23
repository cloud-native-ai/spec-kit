# analyze-r4-a3 findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-r4-a3`
- round: 4 (full re-read of the read domain; prior-round conclusions not inherited)
- read domain: `.specify/specs/127-deterministic-checklist-gate/contracts/*.md` (5 files), `.specify/specs/127-deterministic-checklist-gate/tasks.md`, `.specify/constitution.md`
- criteria owners: `.specify/skills/internal/analyze-artifacts/SKILL.md`, `references/detection-and-severity.md`, `references/validation-and-report.md`
- concurrency: requested=24, effective=1, effective_reason=single-unit
- severity counts: CRITICAL=0, HIGH=1, MEDIUM=6, LOW=4 (total 11)
- anomaly: 未发现异常

## Findings

### r4-a3-F001 — HIGH — inconsistency

- **artifact**: `contracts/engine-interface.contract.md:19` (C-07) ↔ `contracts/check-rules.contract.md:15` (C-14); also `contracts/template-methodology-wiring.contract.md:11` (C-27), `contracts/engine-interface.contract.md:17` (C-05), `tasks.md:194` (T008), `tasks.md:199` (T013), `tasks.md:18` (DoD-1)
- **statement**: C-07 closes the no-`--lint` mode to "仅运行四项结构检查", and C-27 pins "四项结构检查" to C-08…C-12 (chk-contiguous / traceability / forbidden-leading / file-line; C-14 excluded, DoD-1 names the same four). C-14 nevertheless requires the validator to emit a `soft-cap-overflow-undeclared` warning finding when item count exceeds the cap without declaration, without naming a mode; C-07's `--lint` mode also runs only selected lint rules. The two clauses classify the same object (the default-mode check set) into incompatible closed sets — the soft-cap check is neither one of the "四项结构检查" nor a lint rule, and C-05/C-14 never define a `checks[]` entry (label/status) carrying it.
- **evidence**: C-07 line 19: "不带 `--lint` 时仅运行四项结构检查"；C-27 line 11: "MUST 承载四项结构检查（C-08…C-12）、三条 lint（C-17…C-21）"；C-14 line 15: "超限而无有效声明 MUST 报 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding"；`grep -n "soft-cap" contracts/*.md` returns only C-14/C-15/C-26/C-27 and no `checks[]` label for soft-cap；T013 line 199 and T003 line 180 require the warning fixture.
- **propagation_surface**: `tasks.md T008/T013/T003 → scripts/python/validate-checklist.py + tests/contract/test_checklist_validator.py`

### r4-a3-F002 — MEDIUM — underspecification

- **artifact**: `contracts/engine-interface.contract.md:17` (C-05); `tasks.md:194` (T008); `tasks.md:181` (T004)
- **statement**: C-05 fixes each `checks` entry to `{label, status, count}` but defines neither what `count` counts (findings per check, scanned items, or rule invocations) nor how a per-check `status` is derived when a check yields only warning findings or is degraded (T008 defines only the top-level `status` derivation: error if any error finding, else degraded if file-line degraded, else ok). T004 asserts the key names only, so two different implementations could both satisfy the contract while producing incompatible `count`/per-check `status` values.
- **evidence**: `grep -noE 'count' contracts/*.md` returns only the C-05 key list at line 17 (`checks` `{label, status, count}`); T008 line 194 repeats the tuple without semantics and defines only top-level `status`; C-05 line 17 gives no per-check status mapping.
- **propagation_surface**: `tasks.md T004/T008 → scripts/python/validate-checklist.py, tests/contract/test_checklist_validator.py`

### r4-a3-F003 — MEDIUM — underspecification

- **artifact**: `contracts/lint-rules.contract.md:11-13` (C-19, C-20, C-21) vs `contracts/lint-rules.contract.md:14` (C-22) and `contracts/engine-interface.contract.md:18` (C-06)
- **statement**: C-18 explicitly emits an `error finding`, but C-19/C-20/C-21 only say "报 finding"/"冲突 finding" and state no severity (C-19 also states no finding label; C-20's dangling-anchor finding label is only covered indirectly by C-21's "所有 finding 以 `label=credential-channel-cross-reference` 发出"). C-22 requires each lint's red fixture to emit a rule-labelled finding and exit 1, and C-06 defines exit 1 as "at least one error finding". A warning-severity implementation satisfies C-19/C-20 text yet breaks C-22 and C-06.
- **evidence**: `grep -n "error finding" contracts/lint-rules.contract.md` hits C-18 only (line 10); C-19 line 11 / C-20 line 12 / C-21 line 13 use unqualified "报 finding"；C-22 line 14: "红 fixture 产生对应规则名 label 的 finding 且以退出码 1 收束"；C-06 line 18: "1 = 至少一个 error finding".
- **propagation_surface**: `tasks.md T019/T020/T003 → scripts/python/validate-checklist.py + tests/unit/test_validate_checklist.py`

### r4-a3-F004 — MEDIUM — duplication

- **artifact**: `contracts/check-rules.contract.md:15` (C-14) & `contracts/template-methodology-wiring.contract.md:10` (C-26)
- **statement**: C-14 and C-26 restate the same soft-cap normative rule near-verbatim — `SOFT_CAP_ITEMS` single ownership; ≤ cap needs no declaration; over cap with a `**Overflow**:` declaration (reason + coverage map) is allowed with no finding; over cap without declaration yields `soft-cap-overflow-undeclared` warning; no second numeric hard cap; historical dated checklists are not rescanned — and both bind [[STR-006]], instead of one clause owning and the other referencing. Under constitution Principle XIV (`constitution.md:388-391`) a duplicated normative rule is not one of the three legitimate duplicates (regenerated copy / test-pinned literal / dated record); C-26 additionally names the methodology page "唯一收敛 owner" while C-14 legislates the same rule for the validator with no cross-reference between the two clauses.
- **evidence**: C-14 line 15 vs C-26 line 10 contain the same six sub-rules in the same order and both cite `[[STR-006]]`; neither clause cites the other; `grep -n "SOFT_CAP_ITEMS\|soft-cap-overflow-undeclared" contracts/*.md` hits C-14 and C-26 with identical semantics.
- **propagation_surface**: `none` (both statements are consistent today; no downstream artifact diverges; capped at MEDIUM)

### r4-a3-F005 — MEDIUM — inconsistency

- **artifact**: `contracts/adjacent-distribution-guard.contract.md:16` (C-41) ↔ `tasks.md:53` (Plan-Derived Coverage row 13) ↔ `tasks.md:296` (T044)
- **statement**: C-41 requires the five `**Input**` quotes of `requirements.md` to stay verbatim and "在任何后续阶段不被改写"; T044 says "confirm requirements.md FR/SC/Input unchanged"; but row 13 records Action=`update` with Note "仅当逐字复验失败时就地修复 Input；否则只读". On the same object (`requirements.md` **Input** quotes) the clauses give mutually exclusive instructions for the failure branch: one forbids any later-stage rewrite, the coverage row authorizes an in-place edit.
- **evidence**: row 13 line 53 text; T044 line 296 text; C-41 line 16 text. Recomputable by reading the three lines.
- **propagation_surface**: `tasks.md T044 → requirements.md **Input** quotes; test-evidence/verbatim-check-tasks.txt`

### r4-a3-F006 — MEDIUM — underspecification

- **artifact**: `contracts/lint-rules.contract.md:9-10` (C-17, C-18); `tasks.md:215` (T018)
- **statement**: C-18 defines comparison pairs as "同一被引用 FR/SC 与其 checklist 项之间（项内 `FR-nnn`/`SC-nnn`/`Req §...` 锚）", while C-17 defines predicate extraction only for "FR/SC 定义行与 checklist 项". A `Req §...` anchor names a section, not an FR/SC definition line; the contract does not say what the other side is extracted from for a section anchor (section prose? FRs inside that section?) or whether such anchors are skipped — the fallback "单端缺该维不报" is not stated to cover it. T018 repeats the same pairing without elaboration.
- **evidence**: C-17 line 9: "对 FR/SC 定义行与 checklist 项提取三维谓词"；C-18 line 10: comparison-pair parenthetical lists `Req §...` among item anchors；T018 line 215: "referenced FR/SC vs checklist item anchors (`FR-nnn`/`SC-nnn`/`Req §...`)".
- **propagation_surface**: `tasks.md T018/T003 → scripts/python/validate-checklist.py, tests/unit/test_validate_checklist.py`

### r4-a3-F007 — MEDIUM — underspecification

- **artifact**: `tasks.md:279` (T038); `tasks.md:97` (Format: "description with file path"); `tasks.md:307` (T046); `tasks.md:29` (GATE-1)
- **statement**: T038 requires "rerun all seven modules through the unique entrance and record the same-trip re-pin reading" but names no output file — every other evidence-producing task names an explicit `test-evidence/...` path. T038 carries SC-007, and T046 must write `SC-007_status` with named evidence pointers; the evidence sink for the re-pin reading is undefined (and T038 is absent from row 50's owning-task list).
- **evidence**: T038 line 279 contains test-file paths only, no `.specify/specs/127-deterministic-checklist-gate/test-evidence/...` output path; per-task grep for `test-evidence` over the 48 rows returns T001, T002, T006, T016, T021, T022, T024, T027, T028, T030, T032, T033, T036, T037, T039, T040, T041, T042, T043, T044, T045, T046 (T038 absent).
- **propagation_surface**: `tasks.md T038 → verification.md SC-007 evidence pointer`

### r4-a3-F008 — LOW — inconsistency

- **artifact**: `tasks.md:54` (row 14) vs `tasks.md:194` (T008), `tasks.md:214` (T017), `tasks.md:45` (row 5)
- **statement**: Row 14 (`scripts/python/validate-checklist.py`, produce) lists owning tasks `T007, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020` and omits T008 (report assembly "in `scripts/python/validate-checklist.py`") and T017 (`--lint` selection mode "in `scripts/python/validate-checklist.py`"). Row 5 of the same table lists T017 (and T007, T008) as owning tasks for the engine-interface clauses, so the two rows disagree on ownership of the same file.
- **evidence**: row 14 line 54; T008 line 194; T017 line 214; row 5 line 45 (`T007, T008, T017`). Recomputable by joining the 48 rows' file mentions against row 14.
- **propagation_surface**: `tasks.md coverage accounting (row 14)`

### r4-a3-F009 — LOW — inconsistency

- **artifact**: `tasks.md:90` (row 50) vs `tasks.md:247` (T028), `tasks.md:280` (T039), `tasks.md:281` (T040)
- **statement**: Row 50 (evidence-sink class) lists 20 owning tasks but omits three tasks that explicitly write files under `.specify/specs/127-deterministic-checklist-gate/test-evidence/`: T028 (writes `checklist-validator-<checklist-stem>.json`), T039 (writes `init-distribution.txt`), T040 (writes `mirror-parity.txt`). T038's unnamed reading aside (see r4-a3-F007), the row's owning-task enumeration is incomplete for the class it declares.
- **evidence**: row 50 line 90 owning list = `T001, T002, T006, T016, T021, T022, T024, T027, T030, T032, T033, T036, T037, T041, T042, T043, T044, T045, T046, T047`; T028 line 247 writes `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`; T039 line 280 writes `test-evidence/init-distribution.txt`; T040 line 281 writes `test-evidence/mirror-parity.txt`.
- **propagation_surface**: `tasks.md coverage accounting (row 50)`

### r4-a3-F010 — LOW — inconsistency

- **artifact**: `tasks.md:74-76` (rows 34–36) vs `tasks.md:73` (row 33) and `tasks.md:248` (T029)
- **statement**: T029 runs `regen-command-copies.py` "across the four existing tool directories (`.claude/commands`, `.github/prompts`, `.opencode/command`, `.qoder/commands`)" and row 33 lists owning tasks `T029, T031`, but rows 34–36 (the other three per-tool copy groups of the same regeneration) list only `T031`. The same operation is credited differently across the four sibling rows.
- **evidence**: T029 line 248 names all four directories; row 33 line 73 `T029, T031`; rows 34–36 lines 74–76 `T031` only.
- **propagation_surface**: `tasks.md coverage accounting (rows 34–36)`

### r4-a3-F011 — LOW — inconsistency

- **artifact**: `tasks.md:92` (Fact Impact Sweep) vs `tasks.md:82-83` (rows 42–43), `tasks.md:279` (T038), `tasks.md:182` (T005)
- **statement**: Line 92 says the affected entries of "F5 / F6 / F7 / F8 / F10" are all mapped to "T005（红先预写）+ T038（同趟复验/更新）", but F7's two affected entries (`tests/contract/test_feedback_step_reference_form.py`, `tests/contract/test_docs_step_injection.py`; rows 42–43) are comment-only size refreshes owned by T038 only; T005 line 182 explicitly says "the two comment-only size-refresh files stay with T038". The sweep sentence overstates F7's T005 mapping.
- **evidence**: line 92 text; rows 42–43 lines 82–83 owning task `T038` only; T005 line 182 parenthetical; T038 line 279 "2 files carry comment-only size refreshes".
- **propagation_surface**: `tasks.md coverage accounting (line 92)`

## Verified clean (read-domain mechanical checks)

- Contract closure: 42 clause definitions `C-01`…`C-42` unique and contiguous (engine-interface 7, check-rules 9, lint-rules 7, template-methodology-wiring 9, adjacent-distribution-guard 10); every clause-level FR tag matches its contract header FR list, and the union across contracts covers FR-001…FR-028.
- Clause references: all `C-NN` prose references within contracts/tasks resolve (`C-16`, `C-17`, `C-08…C-12`, `C-17…C-21` and all `[green:]` targets exist in the named file).
- Green claims: 42 `[green: contracts/<file>#<C-NN>]` claims on task rows, 42 unique clause ids, zero duplicates, zero missing, zero extra; each contract's claims are in ascending clause order in document order; every claimed file matches the clause's contract file.
- FR/SC coverage: 48 task rows `T001`…`T048`; every row has an explicit 承载 tail; 28/28 FR and 9/9 SC appear in 承载 tails (all 28 FR ids, all 9 SC ids).
- Dependencies: 52 `[blockedBy: ...]` tags; all targets exist, all are earlier rows, graph is acyclic; the 5 unblocked rows are exactly T001–T005.
- Tests Mode ON / red-first: T006 (blockedBy T003,T004,T005) is the last pre-implementation gate; all implement/content edits (T007+) are transitively blocked by T006; T005 pre-authors 5 pinned-module assertions + T038 the 2 comment-only refreshes; GATE-5 awk block scan tested on good / missing-key / duplicate-key / outside-block samples (rc 0/1/1/1); GATE-1…GATE-4 literal checks are decidable as written; GATE-3 closure-row exemption matches T047/T048.
- Coverage table arithmetic: 13 spec-stage + (17 explicit + 26 + 58 + 27×4 + 58 = 267 feature-delivery) + 10 pinned-test + 2 lifecycle-target = 292, matching the Basis line; evidence-sink class row mirrors C-39's four evidence sinks.
- Constitution alignment (read-domain): Tests Mode ON vs Principle IV; Pre-Status-Flip Gate sequencing (T048) vs Principle VII; no new daemon/registry vs Principle IX; principle-pointer discipline in C-15/C-27 vs XIV; validator script surface vs XXI; check-ignore/classify checkpoints (T001/T024/T039/T042) vs XXVI; C-41 vs XXV.

## Cross-domain notes (not used as judgment basis)

- `[[STR-001]]`…`[[STR-006]]` token resolution lives outside the read domain (requirements/feature-ref) — not resolved here.
- FR/SC definition text, plan `Expected Artifact Set` / `Mirror Obligations` member enumeration, `verification.md`, `.specify/features.md`/detail rows, and the existence of referenced out-of-domain scripts/tests were not read; all findings above are derived solely from the read-domain files.
