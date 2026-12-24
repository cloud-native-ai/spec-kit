# verify-r1 — fresh-context independent verification of analyze repair-r1 (126-analyze-report-persistence)

- verifier: fresh-context independent verify-r1 (leaf, read-only; not repair-r1, not a1/a3, not verify-h1/h2)
- date: 2026-12-23 (UTC)
- workdir: `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence` (only read basis)
- target commit: `1c4264fbd` (`fix(126-analyze-report-persistence): analyze repair-r1 — close 7 confirmed HIGH`)
- authorities re-read at current tree: `AGENTS.md` (symlink → `.specify/instructions.md`), `requirements.md`, `contracts/*.contract.md`, `data-model.md`, `tasks.md`, `plan.md` (§ Expected Artifact Set), `quickstart.md`, `feature-ref.md`, `.specify/shared/guidelines/closed-set-claims.md`, `.specify/shared/guidelines/one-source-of-truth.md`, `test-evidence/repair-r1.md`, `test-evidence/repair-r1-gates.txt`, `test-evidence/verbatim-baseline.json`, `test-evidence/verbatim-check.txt`, `test-evidence/analyze/a1-findings.md`, `a3-findings.md`, `verify-h1.md`, `verify-h2.md`
- concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
- independence note: every closure below was re-measured from current artifacts, not taken from `repair-r1.md`; repair's self-reported Gate 8/9/12 readings were independently recomputed.

## A. Closure verdicts for the 7 confirmed HIGH findings

| Finding | Original HIGH claim | Verdict |
|---------|---------------------|---------|
| a1-F001 | FR-001/SC-010 verbatim window undefined + no durable baseline/fingerprint | **still-open** (repair introduced a window inconsistent with its own baseline) |
| a1-F002 | FR-004/Edge:220/SC-004 closed write surface omits round record/round.json | **closed** |
| a1-F003 | FR-014/SC-005 definition-point count has no mechanical predicate | **closed** |
| a1-F004 | US3-1 range locus conflicts with single-line grammar; malformed-locus attribution unpinned | **closed** |
| a1-F005 | SC-009 does not carry Closed-Set Claims five elements | **closed** (textual five-element carriage; new allowed-delta defects reported in B) |
| a3-F001 | C-33 vs T029/DoD-6/row 36 allowed-delta definitions mutually exclusive | **closed** (five-place wording now aligned; new real-change-set defect reported in B) |
| a3-F002 | Round N+1 representation of prior-round closed findings undefined/conflicting | **still-open** (valid fixed+match path pinned; prior-round `fixed` without a fixed+match round remains undecidable across C-11/C-13/C-18) |

### a1-F001 — still-open

- **Anchors re-opened**: `requirements.md:233` (FR-001), `requirements.md:366` (SC-010), `requirements.md:379` (SC-010 Source), `test-evidence/verbatim-baseline.json:6-19`, `test-evidence/verbatim-check.txt:4-12`.
- **What repair did**: FR-001 now pins §1/§2 windows and declares durable baseline/fingerprint `test-evidence/verbatim-baseline.json` (tracked — `git ls-files --error-unmatch` succeeds). §1 recomputation is exact: literal extract between `User description: "` and the next `"` = 113 chars, sha256 `f2fdae7b2e665f02ae9fdfb0fbe8fa7b825e4b292db18dd8d7745967a3bb737b`, equal to baseline (`verbatim-baseline.json:12-13`) = True.
- **Residual defect (§2 window)**: FR-001 says "§2 载荷 = … 自 `主题：` 起至下一个 `## ` 标题之前的全部字符（`> ` blockquote 前缀与空行逐字计入，不做空白归一化）；简报侧使用同一窗口（… §2 = … 正文去除首尾空行）". `verbatim-baseline.json:8` repeats "blank lines included; no whitespace normalization" for the requirements side and says brief-side "surrounding newlines stripped"; its recorded payload (`verbatim-baseline.json:16-18`) is 595 chars / sha256 `3c629a10a81a155f24083bbdd663896774eedbe0a0332487cb64d2a126ce5bf2`, ending at `**` with no newline.
- **Independent recomputation on current `requirements.md`**:
  - literal window "from `主题：` to before next `## ` heading" (lines 49–57, includes the blank separator line 56): **597 chars**, sha256 `79fa1e1a3b0c7caa8fe33dd98e645d7afe64c01d2c75bed82e9bb2d901b4c3ec`, tail `'driver/**`\n\n'` — **≠ baseline 595 / 3c629a…**;
  - only after `rstrip('\n')` (or strip surrounding blank lines, which FR-001 specifies only for the brief side) does it become 595 and equal baseline.
- **Why still-open**: FR-001's requirements-side window ("全部字符 … 空行逐字计入，不做空白归一化") literally yields 597 chars and a different sha256 than the canonical baseline (595). SC-010 (`requirements.md:366`) requires "逐字符一致 … 判据：逐字比对差为空且 `sha256` 一致", so an independent verifier following FR-001 literally gets FAIL while repair's Gate 8 (which evidently stripped trailing newlines) got equal=True. The repair removed "undefined window" but replaced it with a window whose literal reading contradicts its baseline and the brief-side rule ("简报侧使用同一窗口" yet brief side strips outer blank lines). Two independent verifiers get different verdicts → SC-010 remains undecidable/contradictory. (New HIGH N-01 in §B is this same repair-introduced mismatch.)

### a1-F002 — closed

- **Anchors re-opened**: `requirements.md:239` (FR-004), `requirements.md:221` (Edge Cases — write 面越界), `requirements.md:360` (SC-004), plus consistency alignments `requirements.md:95` (US1 narrative), `:105` (US1-3), `:390` (Clarifications); counterparts `contracts/persistence-carrier.contract.md:15` (C-05) and `data-model.md:149` (E-14 `write_surface`).
- **Current text**:
  - FR-004: "获准写面仅限：持久化载体四件文件（report/ledger/digest/round record，即 `<spec-dir>/analyze-reports/round-<NN>/` 下的 `report.md`、`findings.jsonl`、`digest.json`、`round.json`）与既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）";
  - Edge:221: "除持久化载体四件文件（report/ledger/digest/round record：`report.md`、`findings.jsonl`、`digest.json`、`round.json`）与 Wrap-up 记账外，analyze 不写任何文件；写其他路径（包括分析对象产物）即违规";
  - SC-004:360: "新增/更新仅限持久化载体四件文件（report/ledger/digest/round record：`<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`）路径与既有 Wrap-up 记账".
- **Consistency check**: C-05:15 names the same four-file collective write surface under `<spec-dir>/analyze-reports/round-<NN>/` plus Wrap-up; E-14:149 `write_surface` = `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}` + Wrap-up. The conflict between "writing round.json violates FR-004" and FR-002/FR-005/FR-010 requiring `round.json` is gone.
- **Residual grep**: old closed-enumeration forms `report/ledger/digest (文件|路径)` / `除声明的 report/ledger/digest` return 0 matches in `requirements.md`, `contracts/`, `data-model.md`, `tasks.md`, `quickstart.md`, `feature-ref.md`; remaining hits are only dated analyze/verify/repair records (`test-evidence/analyze/a1-findings.md`, `verify-h1.md`, `test-evidence/repair-r1.md`). Verdict **closed**.

### a1-F003 — closed

- **Anchors re-opened**: `requirements.md:258` (FR-014 predicate), `:361` (SC-005), `:273` (FR-020(e)), `:374` (SC-005 Source), `contracts/owner-and-wiring.contract.md:11,23` (C-21), `contracts/guard-and-boundary.contract.md:11` (C-28(e)), `data-model.md:113` (E-10), `:177` (I-14), `:191` (V-07), `tasks.md:150` (T003(e)).
- **Current text**: FR-014 defines the mechanical counting predicate: (i) counting unit = tracked Markdown file (`.md`, at most 1 per file), a file counts iff all five signature literal groups hit (`report.md`/`findings.jsonl`/`digest.json`/`round.json`; `^[A-Z]-\d{2}$`; backticked `` `open` ``/`` `fixed` ``/`` `deferred` ``/`` `rejected` ``; `after_text` + `sha256`; `touched_loci` + `reused_domains`); (ii) counted surface = `git ls-files '*.md'` minus explicit exclusions `.specify/**`, `.claude/**`, `.github/**`, `.qoder/**`, `.opencode/**`, `tests/**`, `docs/reference/history/**`, `feedback/**`; (iii) the unique allowed hit MUST be `{shared/definitions/analyze-report-definitions.md}`. C-21:11, C-28(e):11, E-10:113, I-14:177, V-07:191, FR-020(e):273, SC-005:361 and T003(e):150 all cite/align to the FR-014 predicate instead of an undefined count.
- **Independent simulation (pre-implement tree)**: `git ls-files '*.md'` = 8065 files (one more than repair's 8064 because `test-evidence/repair-r1.md` is now tracked); after the exclusion prefixes counted surface = 714 files; five-group hits = `[]` (owner page is an implement-time deliverable; non-owner hits = 0; near-misses at 4/5 groups = 0). This matches the expected pre-implement reading and is mechanically reproducible.
- **Round.json field count**: 11 fields consistent across FR-010 (`requirements.md:248`: `schema_version`/`round`/`recorded_at`/`mode`/`verdict`/`scope`/`passes_run`/`sampling`/`touched_loci`/`reused_domains`/`carried`), C-14 (`ledger-records.contract.md:18`), Key Entities (`requirements.md:297`), data-model E-8 (`data-model.md:84-97`); `a1-findings.md:28,76` corrected `12` → `11`. Verdict **closed** (minor residue on `git ls-files` index visibility recorded in §B L-01).

### a1-F004 — closed

- **Anchors re-opened**: `requirements.md:138` (US3-1), `:134` (US3 Independent Test), `:252` (FR-011), `:254` (FR-013), `:359` (SC-003), `:331` (RS-007); `contracts/ledger-records.contract.md:13` (C-09), `contracts/digest-and-checker.contract.md:13` (C-18), `contracts/guard-and-boundary.contract.md:11` (C-28(c)); `tasks.md:150` (T003(c)), `:190` (T012); `feature-ref.md:83` (SC-003 row).
- **Current text**: US3-1: "每个位置形如 `path:line` 且可定位到被分析产物中的一行（行级单行 locus；不支持区间 locus）". FR-011: "语法无效的 locus（按最后一个冒号切分畸形、路径为空、行号非十进制数字或非正行号 [≤0]）不构成合法位置，由检查器判 `invalid`；语法合法但文件缺失、行号越界或行文本变更判 `stale`". FR-013/C-09/C-18 pin the same split (invalid = structural: malformed last-colon split, empty path, non-numeric/non-positive line, missing keys, sha256 not 64 lowercase hex; stale = valid locus but missing file/out-of-range/changed line text/contradictory sha256). SC-003:359, US3 IT:134, RS-007:331 and `feature-ref.md:83` align to the four-state verdict set (`match`/`stale`/`missing-digest`/`invalid`).
- **Residual grep**: `一行/区间` and `三态` have 0 hits in active artifacts (`requirements.md`, `contracts/`, `data-model.md`, `tasks.md`, `quickstart.md`, `feature-ref.md`); hits exist only in dated `checklists/requirements.md:20`, `checklists/requirements-quality-2026-12-16.md:37`, `test-evidence/analyze/*`. Minor DRIFT residue: FR-013's own criterion tail (`requirements.md:254`) still reads "match/mismatch/stale/缺 digest 形态 fixture 判定正确" (recorded MEDIUM M-03). Verdict **closed**.

### a1-F005 — closed

- **Anchors re-opened**: `requirements.md:365` (SC-009), `:378` (SC-009 Source), `feature-ref.md:89`, `tasks.md:257` (T026), `:260` (T029), `:23` (DoD-6), `:37,76` (coverage header/row 36), `contracts/guard-and-boundary.contract.md:16` (C-33).
- **Five elements present inline in SC-009:365**:
  1. baseline referent = feature base `3152eaa21`;
  2. comparison unit = `git diff --name-only 3152eaa21..HEAD` ∪ unignored working-tree changes (`git status --porcelain`, no ignored paths);
  3. allowed-delta source = `plan.md` § Expected Artifact Set 35 named members (hand-written list pinned by guard drift check) ∪ path family `.specify/specs/126-analyze-report-persistence/**` (incl. `tasks.md`, `checklists/**`, `checkpoints/**`, `test-evidence/**`, `notes/**`, `coverage-baseline.txt`);
  4. complement assertion (= byte-identical outside) + enumerated structural invariants inside (contract clauses parseable, JSONL/JSON parseable, existing section order/guard pins unchanged, pointers resolvable);
  5. undefined aggregate words cleared (no `其余`/`未受影响`-style predicate).
  Budget owner (`efficiency-model.md` §2.1), existing spec dir zero-change and segmented-run boundary clauses retained.
- **Match with C-33:16**: same baseline/comparison unit/allowed-delta/complement+invariants/undefined-aggregate wording; EAS row count in `plan.md:202-236` independently counted = 35. Verdict **closed** for the five-element carriage; the allowed-delta realization and drift-guard defects are new findings N-02/N-03 in §B.

### a3-F001 — closed

- **Anchors re-opened**: `contracts/guard-and-boundary.contract.md:16` (C-33), `requirements.md:365` (SC-009), `feature-ref.md:89`, `tasks.md:23` (DoD-6), `:37,76` (header/row 36), `:257` (T026), `:260` (T029).
- **Five-place alignment (token-level check)**: all five places (plus T026 pointer) now use the same allowed-delta: `plan.md` § Expected Artifact Set named members ∪ `.specify/specs/126-analyze-report-persistence/` path family; SC-009/C-33 include the full family examples (`tasks.md`, `checklists/**`, `checkpoints/**`, `test-evidence/**`, `notes/**`, `coverage-baseline.txt`); DoD-6 references C-33 with `tasks.md`/`checklists/**`/`checkpoints/**` and evidence sinks; row 36 is relabelled `allowed-path-family (class)` with "examples only, not a closed enumeration" and C-33 whole-family note; T029 classifies into `Expected Artifact Set member / .specify/specs/126-analyze-report-persistence/ allowed path family (C-33) / violation`, so the three-way classification is no longer mutually exclusive with C-33 and checking off tasks (editing `tasks.md`) is not a violation.
- **Result**: original mutual-exclusion conflict between C-33 and T029/DoD-6/row 36 on non-EAS spec-dir files is eliminated. Verdict **closed**; remaining real-change-set unsatisfiability and drift-guard defects are new findings N-02/N-03 in §B.

### a3-F002 — still-open

- **Anchors re-opened**: `contracts/ledger-records.contract.md:15,17,29,31` (C-11, C-13), `contracts/digest-and-checker.contract.md:13,15,23,25` (C-18, C-20), `contracts/guard-and-boundary.contract.md:11` (C-28(b)/(c)), `requirements.md:247` (FR-009), `:216` (Edge Case), `:273` (FR-020(b)), `:358` (SC-002), `data-model.md:48,59,61,77,158,170,171,186`, `quickstart.md:35-44`, `tasks.md:150,176,190,191`, `feature-ref.md:82`.
- **Main path is pinned**:
  - C-11:15: prior-round closed findings (`disposition: fixed` or `rejected`) retained in round N+1 with `status: "carried"`, `round: N+1`, disposition unchanged (`rejected` keeps non-empty `reason`); retained `fixed` row's N+1 `digest.json` entry MUST carry verbatim the authoritative-round entry (first round declaring `fixed` with digest `match`); retained `rejected` needs no digest entry.
  - C-13:17: New = first appearing this round; Resolved = this-round `fixed` + this-round digest `match`, or a prior-resolved `fixed` row retained per C-11 with disposition unchanged and carried entry still `match`; Carried over = present both rounds without valid `fixed` evidence and disposition not `rejected`; retained `rejected` excluded from all three buckets; missing/stale/invalid `fixed` never counts Resolved (falls to Carried over).
  - C-18:13 applies to carried `status: "carried"` prior `fixed` rows: this round's carried entry must equal the C-11 authoritative-round entry verbatim (`locus`/`after_text`/`sha256`), mismatch → `invalid`; C-20:15 lists the retained-closed-row representation, carried-entry consistency and delta derivation as mechanical checks. These are propagated through FR-009/SC-002/Edge:216/FR-020(b), data-model E-4/E-5/E-7/Delta/I-07/I-08/V-02, quickstart S-2, T003(b)/T009/T012/T013 and `feature-ref.md:82`.
- **Residual undecidable branch (why still-open)**: C-13:17 explicitly recognizes prior `fixed` declarations with missing/stale/invalid digest ("缺 digest/`stale`/`invalid` 的 `fixed` 声明 MUST NOT 计入 Resolved（归 Carried over）"), while C-11:15 defines prior-round closed findings by disposition (`disposition: "fixed"` 或 `"rejected"`) and requires the retained `fixed` row to "原样携带该 ID 在权威轮（首次以 `disposition: "fixed"` 且 digest 核对为 `match` 声明关闭的轮次）的条目". For a prior-round row with `disposition: "fixed"` that never had a fixed+match round (e.g., round 1 declared fixed with missing or stale digest), **no authoritative round exists**. Then:
  - C-11's carry obligation references a nonexistent authoritative-round entry (unsatisfiable);
  - C-18's requirement "本轮 digest `entries` 的同 ID 携带条目 … MUST 与 C-11 权威轮条目逐字一致 … 不一致判 `invalid`" has no authority to compare against;
  - C-13 forces the outcome to Carried over, but no clause says whether the current round may supply a fresh valid digest entry (making the current round the first fixed+match authoritative round) or whether the row is locked as fixed forever (disposition unchanged / no reopen).
  Two readings yield different checker verdicts (`match`/Resolved vs `missing-digest`/`invalid` + Carried over); C-20 requires a program verdict for this state. The joint reading C-08/C-10/C-11/C-12/C-13/C-16/C-18 is therefore still not fully decidable for every prior-round fixed row. Additionally, C-13's Resolved first disjunct dropped the original "上一轮 ID" qualifier ("本轮 `disposition: "fixed"` 且本轮 digest 核对为 `match` 的 ID"), so a new ID declared fixed+match in its first round is simultaneously New and Resolved (buckets not stated disjoint; recorded as M-02).
- **Secondary consequence (M-05)**: once a fixed+match round is fixed as authoritative, a later unrelated edit that changes the anchored line can never be re-anchored — C-11 forces disposition unchanged and the verbatim authoritative-round entry, and C-18 marks any differing entry `invalid`; no re-fix/re-anchor transition exists, so Resolved cannot be regained and the row remains stale/Carried over indefinitely.

## B. New CRITICAL/HIGH findings introduced or left by repair-r1

### N-01 — HIGH — FR-001 §2 window contradicts its own baseline/SC-010 (repair-introduced; residual of a1-F001)

- **category**: F (inconsistency) / acceptance decidability
- **artifact**: `requirements.md:233` (FR-001), `requirements.md:366` (SC-010), `test-evidence/verbatim-baseline.json:8,16-18`, `test-evidence/verbatim-check.txt:11-12`
- **claim**: FR-001's requirements-side §2 window ("自 `主题：` 起至下一个 `## ` 标题之前的全部字符 … `> ` blockquote 前缀与空行逐字计入，不做空白归一化") and the brief-side window ("… 正文去除首尾空行") are declared to be "同一窗口" but differ on trailing blank lines; the baseline payload is the stripped form (595), while the literal requirements-side extraction is 597.
- **evidence**:
  - Independent extraction on current `requirements.md`: lines 49–57 from `主题：` to before `## 既有约束` = 597 chars, sha256 `79fa1e1a3b0c7caa8fe33dd98e645d7afe64c01d2c75bed82e9bb2d901b4c3ec`, tail `'driver/**`\n\n'`; after stripping trailing newlines = 595 / sha256 `3c629a10a81a155f24083bbdd663896774eedbe0a0332487cb64d2a126ce5bf2`, which is what baseline:16-18 records.
  - `verbatim-baseline.json:8` itself says the requirements-side §2 window includes blank lines with no whitespace normalization, yet its payload (line 16) has no trailing newlines; SC-010:366 requires "§2 特性切片载荷逐字一致 … 判据：逐字比对差为空且 `sha256` 一致". Literal comparison therefore fails (597 vs 595, different sha256); repair Gate 8 only matches under an unstated extra strip rule.
- **propagation_surface**: SC-010 acceptance criterion / verbatim verification evidence
- **severity rationale**: conflicting/untestable acceptance criterion backing SC-010 (`detection-and-severity.md:154-157`; `closed-set-claims.md:36`) → HIGH.

### N-02 — HIGH — allowed-delta set omits 21 real change-set paths; T029/DoD-6/SC-009 violation count = 0 remains unsatisfiable

- **category**: F (inconsistency) / acceptance decidability
- **artifact**: `contracts/guard-and-boundary.contract.md:16` (C-33), `requirements.md:365` (SC-009), `tasks.md:23` (DoD-6), `tasks.md:260` (T029), `test-evidence/repair-r1.md:42`
- **claim**: the repaired allowed delta (`plan.md` § Expected Artifact Set 35 named members ∪ `.specify/specs/126-analyze-report-persistence/**` path family) still does not cover the actual comparison-unit change set, so T029's exhaustive three-way classification (`Expected Artifact Set member / 126 spec allowed path family / violation`) marks 21 existing paths as violations and `assert violation count = 0` cannot hold.
- **evidence**:
  - Independent measurement: `git diff --name-only 3152eaa21..HEAD` produces 81 paths; against the parsed 35 EAS rows (`plan.md:202-236`) and the `.specify/specs/126-analyze-report-persistence/` prefix, **21 paths are outside the allowed delta**:
    - `.qoder/agents/sdd-observer-126-analyze-report-persistence.agent.md`, `.specify/agents/instances/sdd-observer-126-analyze-report-persistence.agent.md` (2);
    - `.specify/exec-quant/records/20261216T080420459714Z-e8ae1388.json` … 5 records (all five 2026-12-16 126 exec-quant records);
    - `.specify/feedback/20261216T080420Z-speckit-requirements.md`, `20261216T081351Z-speckit-clarify.md`, `20261216T082927Z-speckit-plan.md`, `20261216T083635Z-skill-create-tasks.md`, `20261216T084142Z-skill-create-checklist.md` (5);
    - `.specify/retention/closeout/20261216T081422Z-…-clarify.md`, `…082929Z-…-plan.md`, `…083641Z-…-tasks.md`, `…084148Z-…-checklist.md` (4);
    - `.specify/session/20261216T080420Z-run-determination-speckit-requirements-….md` … five run-determination records (5).
  - Working tree is clean (`git status --porcelain` empty), so these are committed paths in the comparison unit, not transient untracked files. None is an EAS row (verified by parsing all 35 table rows) nor under the 126 spec path family; none is excluded by C-33's comparison unit ("`git status --porcelain` 不含 ignored 路径" — these are tracked `.specify/` records, not ignored).
  - Consequence: C-33's complement assertion ("允许差异集之外与基线逐字节一致") is false for 21 paths; T029's "assert violation count = 0" and DoD-6's "变更集 ⊆ 允许差异集" are false/unsatisfiable; SC-009's closure criterion ("比较单元内路径对允许差异集之差为空") fails. `repair-r1.md:42`'s claim that `assert violation count = 0` is "now satisfiable on the real change set" is disproven.
- **propagation_surface**: SC-009 containment claim / DoD-6 / T029 scope-closure gate
- **severity rationale**: untestable acceptance criterion + conflicting definition backing SC-009/DoD/T029 → HIGH.

### N-03 — HIGH — C-33/SC-009 drift-guard pin is unsatisfiable or vacuous as written

- **category**: C/F (underspecification + conflicting set predicate)
- **artifact**: `contracts/guard-and-boundary.contract.md:16` (C-33), `requirements.md:365` (SC-009), `tasks.md:150` (T003 guard scope), `tasks.md:260` (T029)
- **claim**: the newly added drift-guard requirement "解析该表成员集合并断言其 = 允许差异集的非路径族成员" (C-33:16; SC-009:365 "解析该表行集合并断言其 = 允许差异集的非路径族成员") cannot be satisfied as a meaningful guard because the EAS table contains paths inside the path family.
- **evidence**:
  - Parsed `plan.md:202-236`: EAS table = **35** rows; **12** of them are under `.specify/specs/126-analyze-report-persistence/` (`plan.md`, `research.md`, `data-model.md`, `quickstart.md`, 5 contracts, `feature-ref.md`, `verification.md`, `requirements.md`), leaving **23** outside the path family.
  - Under the literal set reading ("允许差异集的非路径族成员" = allowed-delta paths not under the path family), that set has 23 members, while "该表成员集合" has 35 → assertion `35 = 23` is false/unsatisfiable.
  - Under the alternative component reading (the 35 named-member component as opposed to the path-family class), "允许差异集的具名成员" is itself defined as the table rows, so parsing the table and asserting equality to that definition is circular — unless the guard embeds an independent literal expected list, which C-33/SC-009 do not specify; a guard that cannot go red when the list drifts violates `closed-set-claims.md:19`/`AGENTS.md` Fast Fail ("a check that would not go red when its subject breaks proves nothing").
  - No task assigns authoring this drift guard: T003:150 enumerates FR-020(a)-(e) guard cases plus "structural assertions on owner page / framework-map / consumer surfaces pinned literals" and does not mention parsing the EAS table or a drift check; T029:260 only cites "pinned by the guard drift check" (T029 writes scope-closure.txt/verification.md, not the test module).
- **propagation_surface**: C-33/SC-009 containment allowed-delta pinning (Closed-Set Claims element 3) → SC-009 acceptance / T029 gate
- **severity rationale**: a required drift guard backing SC-009 is unsatisfiable/undecidable → containment claim void (`closed-set-claims.md:19,31,36`) → HIGH.

## Residue (MEDIUM / LOW, non-blocking)

### MEDIUM

- **M-01** — EAS drift guard has no authoring task: C-33:16 requires `tests/contract/test_analyze_report_persistence.py` drift guard, but T003:150 (guard module author) omits it and T029:260 only references "pinned by the guard drift check"; T026:257 only reviews compliance. Missing task coverage for a C-33 element.
- **M-02** — C-13:17 Resolved first disjunct dropped the original "上一轮 ID" qualifier ("本轮 `disposition: "fixed"` 且本轮 digest 核对为 `match` 的 ID"): a finding first appearing this round and declared fixed+match is simultaneously New and Resolved; the three buckets are not declared disjoint (a new finding fixed+match is ambiguous to fixture/checker unless explicitly noted).
- **M-03** — FR-013 criterion tail (`requirements.md:254`) still says "match/mismatch/stale/缺 digest 形态 fixture 判定正确（SC-003）": `mismatch` is not a defined verdict and `invalid`/`missing-digest` naming is stale relative to the four-state body and SC-003:359.
- **M-04** — FR-021 (`requirements.md:274`) checker duty enumeration was not updated for the repair-added C-20 checks (retained closed-row representation, carried-entry == authoritative-round entry equality, rerun delta derivation); C-20:15 now imposes checks absent from the FR it cites.
- **M-05** — authoritative-round freeze has no re-anchor path: once a finding is fixed+match in round R, C-11:15/C-18:13 force disposition fixed and the verbatim round-R entry forever; a later unrelated edit changing the anchored line makes the carried entry `stale` permanently (C-13 falls to Carried over), with no rule allowing a new fixed digest entry/round. Underspecified lifecycle edge.

### LOW

- **L-01** — FR-014's counted surface is `git ls-files '*.md'` (index only); a freshly created but untracked owner page yields 0 hits and would fail the guard's "hit set = {owner}" assertion until staged/committed. Test-time tracking precondition is not stated.
- **L-02** — SC-005:361 restates the FR-014 exclusion list and five-group shorthand instead of pointer-only; currently byte-identical to FR-014 but duplicates a detail in the same spec chain (drift risk).
- **L-03** — C-21:11 summary of excluded surfaces ("镜像、dated 设计来源 [含本规格 requirements.md、contracts/、data-model.md]、per-tool 副本与 guard copy") omits `docs/reference/history/**` and `feedback/**` from FR-014's exclusion list; C-21 cites FR-014 as owner, so treated as an incomplete summary pointer only.

## Summary

- **closed HIGH: 5/7** (a1-F002, a1-F003, a1-F004, a1-F005, a3-F001)
- **still-open HIGH: 2/7** (a1-F001 — §2 window contradicts baseline; a3-F002 — prior-round fixed without fixed+match remains undecidable)
- **regressed: 0/7** (a1-F001 is classified still-open; repair introduced the mismatched window N-01)
- **new CRITICAL: 0 / new HIGH: 3** (N-01 FR-001 §2 window vs baseline/SC-010; N-02 allowed-delta misses 21 real change-set paths; N-03 drift-guard pin unsatisfiable/vacuous + unassigned)
- **residue MEDIUM/LOW: 8** (5 MEDIUM / 3 LOW)
- **concurrency reading**: requested=24 / effective=1 / effective_reason=single-unit
- **verification mode**: read-only; only this `test-evidence/analyze/verify-r1.md` was written.

## Anomalies

未发现异常

