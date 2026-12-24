# Analyze package a3 — round 2 full re-run findings (contracts × tasks × constitution)

- Line: `135-path-time-positioning` · Run: `r20261222T101738Z-135a` · Package: `analyze-r2-a3` · Round: 2 (full re-run — repair-r1 touched 3/3 domains and contract surfaces)
- Read domain: 4 contracts (`positioning-semantics`, `grammar-and-anchors`, `engine-interface`, `declaration-and-wiring`), `tasks.md`, `coverage-baseline.txt`, `.specify/constitution.md`, `test-evidence/analyze/a3-findings.md` (carried disposition / residue only)
- Mode: bounded read-only analysis; only this file written; no commit/push/dispatch.
- Concurrency reading: `requested=24 / effective=1 / effective_reason=single-unit` (analysis package, not a verifier).

## Summary

### New findings (round 2)

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 3 |
| LOW | 0 |
| **Total** | **3** |

### Carried dispositions (a3-F001…a3-F011)

| Disposition | Count |
|-------------|-------|
| fixed | 4 (a3-F001, a3-F002, a3-F004, a3-F005) |
| deferred | 7 (a3-F003, a3-F006, a3-F007, a3-F008, a3-F009, a3-F010, a3-F011) |
| rejected | 0 |
| **Total** | **11** |

### Residue (open prior findings, not re-counted as new)

| Severity now | Count |
|--------------|-------|
| HIGH | 0 |
| MEDIUM | 5 (a3-F006, a3-F007, a3-F008, a3-F009, a3-F010) |
| LOW | 2 (a3-F003 downgraded, a3-F011) |
| **Total** | **7** |

### Mechanical re-check (PASS unless listed as finding)

- 62 clauses C-01…C-62 exist exactly once across the 4 contracts (14 + 19 + 15 + 14); every clause's trailing `(FR…; SC…)`
  marker equals its traceability-table row; each contract header FR coverage equals its traceability FR union; union =
  FR-001…FR-023 (23) and SC-001…SC-010 (10).
- `tasks.md`: 90 tasks T001…T090 sequential; 62 `[green:]` tags, each clause exactly once, per-contract ascending;
  28 `[P]` rows have disjoint write targets; every `[blockedBy:]` resolves to an earlier task, no cycle; closure of T090
  covers all 89 earlier tasks (T085 covers T001–T084); Plan-Derived Coverage = 80 rows (74 expected-artifact + 6
  affected-pinned-test), all owning task IDs exist; GATE-1…GATE-6 = 6; DoD-1…DoD-10 = 10; 6 user-story phases;
  all 23 FR / 10 SC appear in task 承载 lines; GATE-1 and T011 name the same 24 test modules.
- `coverage-baseline.txt`: 787 lines; header line 2 excludes 135; `LC_ALL=C sort -c` clean; no 135 clause entry;
  consistent with T002's claimed 62/23/0/ok accounting declaration.
- Constitution v1.23.0 (26 principles): no CRITICAL conflict found. Principles IV (Tests Mode ON; T004–T010 red-first,
  T082 drills), VII (GATE-3/GATE-4/DoD-1/DoD-8/T086 SC status blocks), IX (no new runtime/daemon/dependency), XIV
  (single owner/fact/engine; mirrors generated), XVI (fast-fail clause injected at dispatch), XXI (C-44 + T035),
  XXV (C-01 Input preservation + T003/T088), XXVI (Gitignore two checkpoints, GATE-6, T001/T082/T085/T088) are honored.
- Repair-r1 verification (in-domain diff `ffc1b5f42^..ffc1b5f42` + current text): a3-F001/F002/F004 closed and a3-F005
  closed; no dependency cycle or green-point/coverage drift introduced by the repair. a3-F003 wording remains (residue
  deferred LOW per round-1 downgrade, not re-counted HIGH).

---

## Carried dispositions (a3-F001…a3-F011)

| finding_id | prior_severity | disposition | 依据 (current location / verified repair) |
|------------|----------------|-------------|--------------------------------------------|
| a3-F001 | HIGH | fixed | `tasks.md` L218–L223 (T004–T009 `[blockedBy: T001,T002,T003]`), L224 (T010), L225 (T011), L226 (T012), L234 (T013 `[blockedBy: T010,T011]`), L250 (T018 adds T012), L253 (T021 adds T012), L355 (T082 adds T017,T024,T040,T041,T045,T053), L365 (T085 adds T045), L370 (T090 closure = 89/90); recomputed acyclic and T090 depends on all earlier tasks; repair `ffc1b5f42`. |
| a3-F002 | HIGH | fixed | `tasks.md` L26 (DoD-8 named glossary term-registration class), L132 (Allowed-delta note: `.specify/glossary.md` outside EAS map, owned by T087, included via SC-010 named glossary class + T088), L367 (T087), L368 (T088 allowed-delta includes glossary term update class — exact `.specify/glossary.md` only for this feature's term); repair `ffc1b5f42`. (Conditional docs-sync landing is tracked separately as a3-R2-F003.) |
| a3-F003 | HIGH (validator downgraded to LOW) | deferred (residue LOW) | Wording still present: `grammar-and-anchors.contract.md` L35 (C-28 单条判定顺序 begins 语法/路径安全 → 仓时解析) vs `engine-interface.contract.md` L33 (C-45 repo context validation before per-locator), L35 (C-46 environment errors before per-locator), `grammar-and-anchors.contract.md` L41 (C-31 `2 > 1 > 0`). Per round-1 downgrade kept as residue deferred, not re-counted HIGH. |
| a3-F004 | HIGH | fixed | `tasks.md` L206 (T001 check-ignore reading for notes path and each first-written scratch path incl. `.specify/.tmp/`, verdicts in `notes/pre-change-measurements.md`), L355 (T082 mutation-drill `.specify/.tmp/` check-ignore verdicts recorded in `mutation-drill-owner.txt`/`mutation-drill-fact.txt`), L365 (T085 fixtures under `.specify/.tmp/` check-ignore recorded in `notes/quickstart-run.md`), L368 (T088 scope-closure includes check-ignore verdicts for `.specify/.tmp/` paths first written by T082/T085), matching GATE-6 L39; repair `ffc1b5f42`. |
| a3-F005 | MEDIUM | fixed | `tasks.md` L234 (T013 `[blockedBy: T010,T011]`); T014–T017 inherit via T013/T015 chain (L235–L238); L380 Phase 3 note says depends on T010 and T011; baseline freeze T011 now precedes all T013+ edits. |
| a3-F006 | MEDIUM | deferred (residue) | Still open: `tasks.md` L50 Plan-Derived Coverage row 4 omits T003 (C-01 green owner at L208); L64–L65 rows 18–19 still list T040 (L282 edits only owner doc, not `scripts/python/path-time-positioning.py`), contradicting L130 claim. Unchanged by repair-r1. |
| a3-F007 | MEDIUM | deferred (residue) | Still open: `declaration-and-wiring.contract.md` L13 (C-51 allows both `.specify/shared/...` and `shared/...`), L17 (C-53 uses `.specify/shared/...`); `tasks.md` L326–L328 (T055–T057 use `shared/...`), L330–L344 (T059–T072 use `.specify/shared/...`); T008 L222 / T009 L223 do not pin one resolvable literal. |
| a3-F008 | MEDIUM | deferred (residue) | Still open: `engine-interface.contract.md` L15 (C-36 text output still ellipses; parse failure base key set not fixed), L17 (C-37 exit-2 templates still lack illegal action value / `--format` value / conflicting or duplicate option templates required by C-35 L13); `tasks.md` L268–L269 (T027/T028) unchanged. Repair moved `invalid canonical anchor` to invalid-locator only. |
| a3-F009 | MEDIUM | deferred (residue) | Still open: `tasks.md` PLAN CONSTRAINT only at L138; `grep 'PLAN-EDIT\|plan-owned'` has no task row; T088 L368 allowed-delta includes EAS snapshot members without isolating plan-owned artifacts; T090 L370 re-runs GATE-1…GATE-6 with no plan-owned audit gate. |
| a3-F010 | MEDIUM | deferred (residue) | Still open: `declaration-and-wiring.contract.md` L27 (C-58 requires red+green fixture per check class); `tasks.md` L222 (T008 9 functions) and L223 (T009 3 functions) name no red fixture; L355 (T082) requires the 6 guards carry red-green fixtures; DoD-8 L26 requires mutation drill record in `verification.md`, while L355 writes `test-evidence/mutation-drill-*.txt` and L366 (T086) lists only SC blocks + smoke. |
| a3-F011 | LOW | deferred (residue) | Still open: `tasks.md` L330 (T059 lacks `[P]`), L331–L332 (T060/T061 have `[P]`), L408 says T059, T060, T061 in parallel (T060/T061 marked `[P]`); write targets `templates/commands/{implement,review,seal}.md` are disjoint. |

---

## Residue rows (open prior MEDIUM/LOW; not new findings)

| finding_id | severity_now | status | open location |
|------------|--------------|--------|---------------|
| a3-F003 | LOW (downgraded from HIGH) | deferred | C-28 L35 vs C-45 L33 / C-46 L35 / C-31 L41 |
| a3-F006 | MEDIUM | deferred | `tasks.md` L50, L64–L65, L130 vs L207, L281–L282 |
| a3-F007 | MEDIUM | deferred | C-51 L13 vs C-53 L17; `tasks.md` L326–L328 vs L330–L344 |
| a3-F008 | MEDIUM | deferred | engine-interface C-36 L15, C-37 L17, C-35 L13; `tasks.md` L268–L269 |
| a3-F009 | MEDIUM | deferred | `tasks.md` L138, L368, L370 (no plan-owned audit) |
| a3-F010 | MEDIUM | deferred | declaration-and-wiring C-58 L27; `tasks.md` L222–L223, L355, L366, L26 |
| a3-F011 | LOW | deferred | `tasks.md` L330 vs L408 |

---

## Findings (new, round 2)

### a3-R2-F001
- **id**: a3-R2-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 实现执行序（US5 T049/T052/T053 验证前置）→ US5 检查点与守卫记录
- **artifact**: `.specify/specs/135-path-time-positioning/tasks.md` L311 (T049), L314 (T052), L315 (T053), L282 (T040), L326–L344 (T055–T072), L384–L385, L402
- **statement**: US5 验证行未依赖其被验证内容的写入任务：T049/T053 要求 owner 页含第 7 章 `Resolution and Validation Semantics`，但该章仅由 T040 写入且不在其依赖闭包；T052 声明扫描 owner 页与全部 16 个接线源，但 16 源接线在后续 US6 T055–T072 才发生，T052 也无相应依赖。
- **evidence**: T049 L311 `[blockedBy: T048]` 要求 `grep -n '^## '` 恰列 11 章（含 `Resolution and Validation Semantics`）并跑 `test_owner_chapter_structure_and_fact_groups`；T040 L282（US3，`[blockedBy: T039]`）才写入该章。计算传递闭包：T049/T053 闭包不含 T040（T049=21 项、T053=25 项；T082 才显式含 T040）。T053 L315 同样运行 `test_owner_chapter_structure_and_fact_groups`，其依赖仅 T049/T050/T051/T052。T052 L314 `[blockedBy: T051]` 扫描 owner 页及全部 16 接线源，但 16 源编辑在 T055–T072（L326–L344，Phase 8），T052 闭包也不含 T055–T072 与 T040；叙述 L402 声明 "Story complete before moving to next priority"。
- **recommendation**: 为 T049（及 T053，经 T049 继承）补 `T040` 依赖，或令 US5 写入/验证链经 US3 章节写入任务；将 T052 的 16 接线源扫描移至 US6 接线完成之后（如并入 T075/T082 或显式依赖 T055–T072），US5 内仅扫描当时已存在的 owner 页/既有源；同步修正 L384–L385 Phase 依赖说明。

### a3-R2-F002
- **id**: a3-R2-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **propagation_surface**: 引擎确定性契约（resolve/check 输出）→ T034/T043 实现与 T006 守卫断言
- **artifact**: `contracts/engine-interface.contract.md` L29 (C-43), L27 (C-42); `contracts/grammar-and-anchors.contract.md` L19 (C-20), L43 (C-32); `.specify/specs/135-path-time-positioning/tasks.md` L276 (T034), L296 (T043)
- **statement**: C-43 规定输出「只由显式输入、引擎所属仓库的事实与目标仓库 Git 对象状态决定」，但 C-20 的可变 ref 解析依赖目标仓当前 refs/HEAD，C-32 的 `workspace_observation` 依赖工作树目录项/字节与索引状态；这些输入不在 C-43 的确定性来源枚举内，字面读法与 C-32/C-20 对同一 `resolve`/`check` 输出的要求冲突。
- **evidence**: C-43 L29："输出 MUST 只由显式输入、引擎所属仓库的事实与目标仓库 Git 对象状态决定"；C-20 L19："可变 ref MUST 在调用时对当前仓库状态解析一次、归一化完整提交 ID 写入结果"；C-32 L43：`absent`/`clean`/`dirty` 按工作树 `lstat`/字节比较与只读索引查询计算（且条件含解析提交 == 当前 `HEAD`）；C-42 L27 将工作树、索引、refs、对象库并列为仓库树组成部分，说明「Git 对象状态」未涵盖工作树/索引/refs。T034 L276 的确定性断言与 T006 L220 的守卫随之可能在字面和实现间摇摆。
- **recommendation**: 修订 C-43 的确定性来源为显式输入 + 引擎事实 + 目标仓只读状态（对象库、refs/HEAD、索引、工作树；与 C-32/C-42 术语对齐），或明确区分对象派生字段与工作区观察字段的来源；同步 T034/T043 与守卫说明。

### a3-R2-F003
- **id**: a3-R2-F003
- **severity**: MEDIUM
- **category**: coverage gap
- **propagation_surface**: T087 docs-sync 条件分支 → T088 范围闭合 / SC-010 判定
- **artifact**: `contracts/positioning-semantics.contract.md` L35 (C-14); `contracts/declaration-and-wiring.contract.md` L33 (C-61); `.specify/specs/135-path-time-positioning/tasks.md` L26 (DoD-8), L132 (Allowed-delta note), L367 (T087), L368 (T088)
- **statement**: C-14/C-61/T087 允许 docs-sync 评估在 implement 证据要求时按 docs-step 规则落地 `docs/` 记录并披露，但 T088 的 allowed-delta 类别与 DoD-8/L132 的具名类别均未包含任何 `docs/` 落点；若该条件分支触发，SC-010 范围闭合会把被合约允许的改动判为越界。
- **evidence**: C-14 L35 与 C-61 L33 均写「若 implement 证据要求记录，按 docs-step 规则落地并披露」；T087 L367 重复该条件分支；T088 L368 allowed-delta 仅列 EAS snapshot members、spec-subtree evidence class、stage wrap-up records、declared existing-guard updates、glossary term update class（exact `.specify/glossary.md` only）；DoD-8 L26 与 L132 note 也只补了 glossary 类。`docs/` 路径不属上述任一类别。
- **recommendation**: 在 T088 allowed-delta/DoD-8 增补具名 docs-sync 记录类（以 T087 的披露与 docs-step 结论为条件），或将 C-14/T087 收紧为固定 `无需记录` 并说明理由；保持 C-14、C-61、T087、T088、DoD-8 同源。

---

## Coverage & evidence boundary

- Domain covered: 4 contracts (all 62 clauses + traceability tables), `tasks.md` (90 tasks, 80 coverage rows, 6 GATE, 10 DoD,
  dependency graph/closure, `[P]` write targets, `[green:]`, FR/SC 承载 mapping), `coverage-baseline.txt` (787 lines,
  base-sha header, sort order), `.specify/constitution.md` (26 principles), and `a3-findings.md` (carried disposition only).
- All new findings and carried dispositions are based solely on read-domain in-domain text and the in-domain diff of
  repair commit `ffc1b5f42`; no other analyze package findings and no out-of-domain files were read or used as judgment basis.
- Repair-r1 did not introduce a dependency cycle, green-point loss, or a new HIGH/CRITICAL finding; the three new
  MEDIUM findings above are pre-existing residual surface gaps not covered by repair-r1's touched loci.
