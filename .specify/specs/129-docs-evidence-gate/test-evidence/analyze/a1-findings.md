# analyze-a1 findings — 129-docs-evidence-gate

- line: `129-docs-evidence-gate`
- run: `r20261216T075246Z-129a`
- package: `analyze-a1` (analyze round 1, bounded read-only analysis)
- date: 2026-12-16
- read domain (judged): `.specify/specs/129-docs-evidence-gate/requirements.md`; `.specify/specs/129-docs-evidence-gate/checklists/requirements.md`; `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md`; `.specify/features.md` (129 row + header/total); `.specify/features/129-docs-evidence-gate.md`
- write surface: this file only (no existing file modified)
- out-of-domain material is tagged `cross-domain` and is not a judgment basis: constitution text, `plan.md` / `tasks.md` / `contracts/` / `data-model.md` / `quickstart.md` / `feature-ref.md`, `test-evidence/` contents, framework source files, dispatch brief.

## Finding counts

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 3 |
| MEDIUM | 10 |
| LOW | 2 |
| **Total** | **15** |

## Findings

### a1-F001 — HIGH — underspecification
- **id**: `a1-F001`
- **severity**: HIGH
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:195` (FR-001), `:325` (SC-009), `:10` (`**Input**`); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:17-18` (CHK001, CHK002)
- **statement**: FR-001/SC-009 require `**Input**` to contain character-for-character substrings of "派发简报 §1 两条 backlog 原文", but the brief is the only canonical copy and lives at a sanctioned-temp path (in-domain checklist CHK001 names `.specify/.tmp/sdd-loop/tmp/129-docs-evidence-gate/brief-requirements.md`); requirements.md records no durable copy, hash or character-count fingerprint, and does not define the comparison window (split between the two strings at `；` vs `|`, whether quote marks / surrounding whitespace / trailing punctuation belong to the compared slice). After temp cleanup SC-009 is not recomputable from the spec subtree.
- **evidence**: `grep -n '派发简报' requirements.md` → L17, L195, L262, L269, L325, L338 (all references, no embedded copy); `grep -nE '指纹|哈希' requirements.md` → 0 hits; L10 is one concatenated quote; CHK001/CHK002 unchecked at checklist L17-18. `cross-domain`: whether `test-evidence/verbatim-check.txt` embeds the originals was not read/verified.
- **propagation_surface**: `SC-009 acceptance criterion → plan/tasks → verbatim evidence (verbatim-check.txt) / implement verification`

### a1-F002 — HIGH — inconsistency
- **id**: `a1-F002`
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:204` (FR-004), `:221` (FR-012 Q4), `:345` (Q1), `:348` (Q4), `:99`/`:102` (US2 #1/#4), `:318` (SC-002), `:321` (SC-005)
- **statement**: FR-004 states unconditionally "对同一工作树内容，门禁（提交前）与提交后复跑的读数 MUST 一致（同日提交不翻转）" while defining the untracked baseline as the `HEAD` commit date (`git log -1 --format=%cs HEAD`). Whenever HEAD's date is earlier than the new commit's date, an untracked doc whose `as-of` lies in [HEAD date, commit date) passes pre-commit (as-of ≥ HEAD date) and becomes `as-of-stale` post-commit (as-of < new baseline = commit date) — a flip caused only by the commit. Q1/Q4 ("同日提交不翻转（提交前基线 = HEAD 日期，提交后基线 = 同一日期），跨日按既有 as-of 语义") hold only when "同日" means HEAD date == commit date (or as-of == commit date); that condition is absent from FR-004, SC-002 and SC-005, which read as universal claims.
- **evidence**: L204 quoted span; L348 quoted span; L345; fixture arithmetic: HEAD=2026-12-10, doc `as-of 2026-12-10`, commit 2026-12-16 → pre-commit pass, post-commit `as-of-stale`; `grep -n '同日提交不翻转' requirements.md` → L204, L221, L266, L348; SC-002 L318 and SC-005 L321 contain no date precondition.
- **propagation_surface**: `SC-002 / SC-005 acceptance criteria → FR-013 end-to-end guard → gate-then-commit implementation`

### a1-F003 — HIGH — inconsistency
- **id**: `a1-F003`
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:226` (FR-014), `:243` (显式排除项), `:215` (FR-009), `:216-217` (FR-010/FR-011), `:267` (A-06), `:349` (Q5); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:56` (CHK025)
- **statement**: FR-009/FR-010/FR-011 and FR-014's opening clause make `skills/external/create-docs/references/engine-invocations.md` § Validate the owner where the baseline storage form, schema, matching, lifecycle and flags are "拥有并成文" (Q5 repeats schema/identity/lifecycle ownership there; `--help` owns the flag list); yet FR-014 L226 and 显式排除项 L243 say owner pages other than `expression-gates.md` "只允许必要的指针加法". Authoring the new schema/fields in engine-invocations.md is more than a pointer addition, so the two clauses impose mutually exclusive edit surfaces on the same file (Q5 L349 itself limits pointer-only additions to `SKILL.md`). This conditions plan's edit scope and SC-010's allowed-delta set.
- **evidence**: quoted spans L215 ("拥有并成文"), L226 ("既有 owner 页（如 `skills/external/create-docs/SKILL.md` 与引用文档）只允许必要的指针加法"), L243 ("`expression-gates.md` 之外的 owner 页仅允许必要的指针加法"), L349; CHK025 unchecked at checklist L56.
- **propagation_surface**: `plan Expected Artifact Set / SC-010 allowed-delta → tasks edit scope`

### a1-F004 — MEDIUM — underspecification
- **id**: `a1-F004`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:199` (FR-002), `:200` (FR-003), `:174-175` (Edge Cases); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:23,25` (CHK004, CHK006)
- **statement**: FR-002 decides marker-bearing lines on "剥离行内代码后的散文视图" but never defines the stripping mechanics in the requirement: N-backtick open/close matching, unclosed/odd backtick handling, whether spans become equal-length whitespace (offset preservation), and whether the marker offset is located on the masked prose view while grade/as-of/source fields are parsed from the raw line. FR-003 only states the invariant that inline code inside valid fields must not be broken; Edge Cases L174-175 list single/multi-backtick and same-line prose+code but not unclosed spans. Two compliant readers can differ on unclosed-backtick lines and offset mapping.
- **evidence**: `grep -nE '未闭合|偏移|掩码|mask' requirements.md` → 0 hits; L199 only says "剥离行内代码后的散文视图"; L174-175; CHK004/CHK006 unchecked at checklist L23, L25. `cross-domain`: checklist cites contracts C-01/C-02 as the detail carrier; not read here.
- **propagation_surface**: `SC-001 acceptance criterion → evidence-face implementation (marker detection / field parsing) + fixtures`

### a1-F005 — MEDIUM — inconsistency
- **id**: `a1-F005`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:221` (FR-012 Q4), `:348` (Q4), `:266` (A-05); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:61` (CHK027)
- **statement**: FR-012/Q4 name the post-commit equality object "读数三元组" (a triple) but enumerate four components in the same sentence — exit code, evidence face status, finding `(rule, path, line)` set, and degradation `(status, path, line, reason)` set; A-05 enumerates the same four without the word. The label and the list disagree on cardinality and invite a guard that compares only three.
- **evidence**: `grep -no '.\{0,40\}三元组.\{0,60\}' requirements.md` → L215 (identity triple `(kind, path, detail)`, unrelated), L221, L348 ("读数三元组相同 / 完全相同：退出码、evidence face 状态、finding … 集与 degradation … 集", 4 items); L266 A-05 lists the same 4; CHK027 unchecked at checklist L61.
- **propagation_surface**: `SC-005 acceptance criterion → contracts/guards comparing pre/post-commit readings`

### a1-F006 — MEDIUM — underspecification
- **id**: `a1-F006`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:209-210` (FR-006/FR-007), `:346` (Q2), `:264` (A-03), `:180` (Edge Cases); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:36-39` (CHK011–CHK014)
- **statement**: FR-006/Q2 fix pointer-only as "确定性 token 归一" but leave the mechanical criterion open at requirement level: (i) no tokenization rule (token boundaries, CJK/ASCII handling, case folding); (ii) the frame-word list is open-ended ("至少覆盖 owner / 指针 / pointer / 路径 / 路径引用 / 见 / see / reference / ref / 链接 / path 等") while being declared a closed set authored by the owner; (iii) the closed punctuation set is absent from requirements; (iv) conservative cases omit `old == new`, missing first parent and unreadable blob (Edge Cases names only first commit, mixed change, whitespace/punctuation-only change). Different tokenizers can classify the same commit differently, making SC-003 implementation-dependent.
- **evidence**: L209 ("封闭框架词集由 owner 成文"), L346 ("至少覆盖 … 等"), L180 (three conservative cases only), L264; `grep -nE '分词|大小写|tokenizer' requirements.md` → 1 hit at L181 ("不因分词误判", unrelated to tokenizer); no tokenization rule. CHK011–CHK014 unchecked at checklist L36-39. `cross-domain`: checklist points to contracts C-05/C-18 as detail carrier; not read here.
- **propagation_surface**: `SC-003 acceptance criterion → pointer-only diff implementation + fixture guards`

### a1-F007 — MEDIUM — coverage-gap
- **id**: `a1-F007`
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:205` (FR-005), `:318` (SC-002), `:232` (FR-017), `:178` (Edge Cases), `:101` (US2 #3), `:345` (Q1); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:31` (CHK009)
- **statement**: FR-005 and Edge Cases L178 require an unborn-`HEAD` repository (no commits at all) to keep `not-evaluated` degradation with exit 1, and FR-005's 可复算判据 cites SC-002; but SC-002 enumerates only three fixtures (untracked fresh / untracked stale / non-git) and never names an unborn-HEAD fixture; FR-017's minimum guard list likewise says "untracked 基线（pass / stale / 非 git）" with no unborn case; no Given/When/Then scenario covers it (US2 #3 covers only non-git / git-unavailable). That FR-005 branch has no success-criterion fixture and no minimum guard coverage.
- **evidence**: `grep -n 'unborn' requirements.md` → L205, L263, L345 only (absent from L318 SC-002 and L232 FR-017); L101 US2 #3 text; CHK009 unchecked at checklist L31.
- **propagation_surface**: `SC-002 / FR-017 guard coverage → tasks/tests for untracked baseline`

### a1-F008 — MEDIUM — underspecification
- **id**: `a1-F008`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:215` (FR-009), `:217` (FR-011), `:182-184` (Edge Cases), `:347` (Q3); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:43-46` (CHK015–CHK018)
- **statement**: Validate-baseline boundaries needed for exact identity matching are unstated in requirements: (a) schema strictness — "顶层对象含 `entries` … 每条目含 … `note`" does not say whether extra keys, missing `note`, empty strings or wrong types are input errors (CHK015 assumes "恰含"); (b) `path` resolution basis for `--baseline <FILE>` and for each entry's `path` field (cwd vs `<root>`) — identity equality is untestable across `--root` invocations without it; (c) surplus duplicate baseline entries beyond `min(violations, entries)` are not defined as stale or otherwise; (d) the element schema of the incremental `baseline` fields `known` / `new` / `stale` / `counts` (and the `counts` key set) is undefined, so SC-004's "JSON 分类字段" has no exact assertion target.
- **evidence**: L215 ("含 `entries`", "`note`（字符串）"), L217 (`path` / `known` / `new` / `stale` / `counts` named only), L347 Q3; `grep -n '恰含' requirements.md` → 0 hits; CHK015–CHK018 unchecked at checklist L43-46.
- **propagation_surface**: `SC-004 acceptance criterion → validate output / identity implementation + guard assertions`

### a1-F009 — MEDIUM — underspecification
- **id**: `a1-F009`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:216` (FR-010), `:217` (FR-011), `:184` (Edge Cases), `:347` (Q3); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:47-48` (CHK019, CHK020)
- **statement**: The `--action update-baseline` lifecycle contract leaves undecided: element shape of `added` / `removed` / `retained`; exit-code semantics on success and on malformed existing baseline; idempotence of repeated runs; whether `--note <TEXT>` applies only to newly added entries or overrides retained entries' `note` (FR-010 only says retained notes are preserved); whether "冻结" is a distinct entry from `update-baseline`; and flag scoping — whether passing `--baseline` / `--note` to other actions is an input error (exit 2). FR-011/Q3 pin only `--help` visibility and option-vocabulary entry.
- **evidence**: L216 (signature + "输出 `added` / `removed` / `retained` 条目变化并保留留存条目的 `note`"), L217 (validate exit codes only), L347 Q3; `grep -n 'update-baseline' requirements.md` → L184, L216, L217, L265, L272, L347 (none define output shape or exit codes); CHK019/CHK020 unchecked at checklist L47-48.
- **propagation_surface**: `SC-004 / SC-006 → update-baseline action implementation + CLI contract guards`

### a1-F010 — MEDIUM — underspecification
- **id**: `a1-F010`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:221` (FR-012(a)), `:217` (FR-011), `:183` (Edge Cases), `:347` (Q3); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:53` (CHK022)
- **statement**: FR-012(a) requires `G-plan-structure` / `G-implement-structure` rows to point at the reusable baseline invocation, but never states the precondition when the baseline file is absent: FR-011/Q3 make an explicitly declared but missing/unreadable `--baseline` file an input error with exit 2. If the operator row names the default baseline file (`docs/.speckit/validate-baseline.json`, as CHK022 reads it), every project that has not run `update-baseline` gets exit 2 and a permanently red operator gate; no requirement says whether the operator row branches on file existence, requires the file, or treats absence as zero-baseline.
- **evidence**: L221(a); L217 ("基线文件缺失/不可读/格式非法 → 输入错误（stderr 错误 + 退出 2…）"); L183; CHK022 unchecked at checklist L53; `grep -n '基线文件缺失\|文件缺失' requirements.md` → L183, L215, L347.
- **propagation_surface**: `SC-007 operator wiring → expression-gates.md operator rows + plan/implementation`

### a1-F011 — MEDIUM — ambiguity
- **id**: `a1-F011`
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:235` (FR-020), `:326` (SC-010); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:88-89` (CHK039, CHK040)
- **statement**: FR-020's 可复算判据 "守卫/评审抽查；SC-010 可判定" is not a mechanically decidable criterion (no guard name, sample size or pass condition for bilingual headings / user-facing comprehension / closed-set five elements). SC-010's allowed-delta definition is ambiguous: "按被编辑源经依赖映射派生，或由守卫测试钉住" can read as alternative or conjunctive; "本特性规格子树证据类" names no path set (whether `test-evidence/`, `checklists/`, `tasks.md` or dated notes belong to the allowed set is unstated).
- **evidence**: L235, L326 exact phrases; `grep -n '或由守卫测试钉住' requirements.md` → L326 only; CHK039/CHK040 unchecked at checklist L88-89.
- **propagation_surface**: `SC-010 acceptance criterion → closure audit / implement scope-guard`

### a1-F012 — MEDIUM — underspecification
- **id**: `a1-F012`
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:231` (FR-016), `:324` (SC-008); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:68` (CHK031)
- **statement**: FR-016/SC-008 require "源与镜像两种形态行为一致" / "执行同一 fixture 结果一致" without defining the comparison surface (which JSON fields/artifacts are compared beyond exit code; how non-deterministic fields such as timestamps or absolute paths are normalized). SC-008's 判据 only says "两形态执行输出", leaving the equality predicate to the implementer.
- **evidence**: L231 ("两形态执行结果一致"), L324 ("源形态与镜像形态执行同一 fixture 结果一致…判据：`--check` 输出、`cmp`/投影校验、两形态执行输出"); CHK031 unchecked at checklist L68 (asks for exit code + named JSON fields instead of a blanket "一致").
- **propagation_surface**: `SC-008 acceptance criterion → mirror-parity guard / plan contracts`

### a1-F013 — MEDIUM — inconsistency
- **id**: `a1-F013`
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/features/129-docs-evidence-gate.md:8,54,70,102`; `.specify/features.md:137` (129 row); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:7,94`
- **statement**: The feature detail records tasks.md as "35 任务行 / 8 相位（Setup / Foundational / US1–US6 / Polish）" and the index 129 row repeats "35 任务行 / 8 相位", but that enumeration counts 9 phases (Setup + Foundational + six US phases + Polish), and the in-domain checklist reading records "35 任务行 / 9 相位（Phase 1–9）". One of the two counts is false; stage metadata is inconsistent between detail/index and checklist.
- **evidence**: `grep -o '[0-9]* 相位' .specify/features/129-docs-evidence-gate.md | sort | uniq -c` → `3 8 相位` (L8/L54/L102) plus L70 English "8 phases"; checklist L7 "**9** 相位（Phase 1–9）", L94 "9 相位"; 1+1+6+1 = 9; `.specify/features.md` 129 row contains `8 相位`.
- **propagation_surface**: `none` (stage metadata; capped ≤ MEDIUM)

### a1-F014 — LOW — inconsistency
- **id**: `a1-F014`
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:5` (Status), `:27` (Related Feature 裁定理由), `:269` (A-08), `:350` (Q6); `.specify/features.md:137`; `.specify/features/129-docs-evidence-gate.md:6,8,102`; `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:5`
- **statement**: Registry and detail record Feature 129 status `Planned` (detail L8/L102 records plan stage "状态 Draft → Planned"; checklist L5 reads Planned), while requirements.md still carries `**Status**: Draft` (L5) and the Related Feature binding-basis paragraph states the current reading as `Draft` (L27; also A-08 L269, Q6 L350). If the requirements-stage wording is a dated record it is not marked as such; read as live metadata it is stale.
- **evidence**: `grep -n 'Draft' requirements.md` → L5, L27, L29, L269, L350; `.specify/features.md` row 137 Status column = `Planned`; detail L6 `**Status**: Planned`, L8/L102 transition record; checklist L5 `status: **Planned**`.
- **propagation_surface**: `none` (metadata text; capped ≤ MEDIUM)

### a1-F015 — LOW — ambiguity
- **id**: `a1-F015`
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/129-docs-evidence-gate/requirements.md:234` (FR-019), `:239` (显式排除项), `:215` (FR-009); `.specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:75` (CHK035)
- **statement**: FR-019 and the out-of-scope list forbid a "第二登记/分类数据文件" without naming a first file or carving out the mandated `docs/.speckit/validate-baseline.json` declaration store, which records and classifies violations as known/new (FR-009). Under a literal scope audit ("结构化搜索无新增机制", SC-010) the required store could be read as violating the non-goal; the wording lacks the exception.
- **evidence**: L234 ("…第二登记/分类数据文件或新 `/speckit.*` 命令"), L239 ("…登记/跟踪系统、第二分类数据文件…"), L215 (`docs/.speckit/validate-baseline.json` mandate); `grep -n '分类数据文件' requirements.md` → L234, L239; CHK035 unchecked at checklist L75. In-domain context: `.specify/specs/129-docs-evidence-gate/checklists/requirements.md:42` calls that path a consumer-project runtime data file, not a repo deliverable.
- **propagation_surface**: `none` (wording / scope-audit ambiguity; capped ≤ MEDIUM)

## Checklist accountability (H pass)

- Unchecked `[Gap]` items under `checklists/*.md`: **0** (`grep -c '\[Gap\]'` → 0 in both checklist files). Count equation observable: `unchecked (0) + unraised (0) + undispositioned (0) = 0`.
- `requirements-quality-2026-12-16.md` has 40 unchecked `- [ ] CHK###` items whose tags are non-`[Gap]` (Clarity / Coverage / Consistency / …). High-signal ones are raised above: CHK001–002→F001; CHK004/006→F004; CHK009→F007; CHK010→F002; CHK011–014→F006; CHK015–018→F008; CHK019–020→F009; CHK022→F010; CHK025→F003; CHK027→F005; CHK031→F012; CHK035→F015; CHK039–040→F011. Remaining unchecked items query plan/tasks/contracts content outside this package's read domain (`cross-domain`) and are not adjudicated here.

## Verified-consistent in-domain readings (absence-of-finding evidence)

- Counts: 20 FR / 10 SC (5 `final` + 5 `supporting`) / 21 Given-When-Then scenarios / 14 Edge Cases / 16 Assumptions / 8 RS rows / 6 Execution Premises / 7 Clarification Q&A rows / 0 placeholders (`TODO|TKTK|???|NEEDS CLARIFICATION`) — all match both checklists.
- Every FR has `可复算判据` (20/20); every SC has `证据指针` (10/10); all 21 scenarios carry a `承载：` tag; every FR is cited by ≥1 SC; all `承载` references resolve to existing FR/SC ids (0 invalid). FR-001 / FR-019 / FR-020 have no Given/When/Then scenario but are carried by SC-009 / SC-010.
- FR-003's five rule names (`grade-asof-unpaired`, `grade-invalid`, `as-of-malformed`, `as-of-stale`, `source-missing`) are spelled consistently across FR-003 / FR-018 / SC-001 / SC-006.
- Feature linkage: `.specify/features.md` Total Features = 121 = 121 ID data rows; 129 row unique; Status `Planned` = detail Status `Planned`; name / description / Details / Spec paths resolve; Related Feature candidate rows 037 (Implemented), 069 (Implemented), 077 (Ready for Review), 124 (Ready for Review), 125 (Ready for Review) all match the registry rows in name and status; detail `Related Files` paths all exist in the worktree.
- `requirements.md` and the requirements checklist consistently record the requirements-stage reading (342 lines / 30 definition rows) and the post-clarify reading (352 lines / 30 definition rows); `## Clarifications` has 7 appended Q rows (L345-351); `checklists/requirements.md` is fully checked (17 `[x]`) as its historical note states.
- Constitutional alignment was not adjudicated: `.specify/constitution.md` is `cross-domain` (not read); the principles cited in requirements.md § 既有约束 show no in-domain contradiction.

## Systemic observation

- A cluster of requirement-level under-specification sits on mechanically-decided boundaries (F004 prose-view stripping, F006 pointer-only normalization, F008/F009 baseline schema/identity/output, F012 mirror comparison surface, F011 closed-set claim criterion) — each has a matching unchecked CHK item. Pattern noted only; no cluster-level severity uplift applied.
