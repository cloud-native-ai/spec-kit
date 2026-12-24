# analyze 合并报告 — 126-analyze-report-persistence

- **Line / stage / run**: `126-analyze-report-persistence` / `analyze`（round-1 检测 → 2 次修复回环 → fresh-context 独立验证 → 收敛归并）· run `r20261223T102210Z-126b` · 2026-12-23
- **归并**: analyze integrate（只读整合分析证据产物；不改制品设计、不改代码、不迁移状态）
- **收敛 verdict**: **converged** — blocking CRITICAL/HIGH = **0**（verify-r2 独立判定）
- **输入证据（只读）**: `a1-findings.md`（39: 0C/5H/27M/7L）· `a2-findings.md`（11: 0C/0H/7M/4L）· `a3-findings.md`（15: 0C/2H/8M/5L）· `verify-h1.md`（5/5 confirm）· `verify-h2.md`（2/2 confirm）· `verify-r1.md`（5/7 closed + 2 still-open + 3 new HIGH + residue 8）· `repair-r1.md` · `repair-r2.md`（4 blocking + M-01…M-05 closed）· `verify-r2.md`（converged: 4/4 blocking closed, 5/5 MEDIUM closed, new C/H 0, regressed 0, residue 6）
- **整合产物**: `test-evidence/analyze/merged-report.md`（本文件）· `test-evidence/analyze/findings.jsonl`（82 行机器可读 ledger）· `test-evidence/analyze.jsonl`（E3 stage-status + 4 条 verifier-dispatch）· `test-evidence/analyze-gates.txt`（门读数）
- **并发读数**: requested=24 / effective=1 / effective_reason=single-unit
- **只读证明**: 本步仅新增上列分析证据文件与 Wrap-up 记账；不修改 requirements/plan/contracts/data-model/tasks/代码；不 push/不切分支。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 / 动作 | 结果 | 门/验证判定 |
|---|---|---|
| R1 检测（a1 → a2 → a3） | 65 条：C 0 / H 7（a1-F001…F005、a3-F001、a3-F002）/ M 42 / L 16 | 初始检测，待独立验证 |
| verify-h1 · verify-h2（fresh-context 独立验证波） | sent 7 → confirm 7 / downgrade 0 / reject 0（h1 5/5、h2 2/2） | 7/7 HIGH 确认；downgrade 率 7/7 未降级=0/7 |
| repair-r1（commit `1c4264fbd`） | 确认 HIGH 闭合 5/7（a1-F002…F005、a3-F001）；still-open 2（a1-F001、a3-F002）；附带闭合 MEDIUM 3（a1-F017、a2-F001、a3-F003） | 2 条仍开放，进入复验 |
| verify-r1（commit `da39114c3`，fresh-context 独立复验） | closed 5/7；still-open 2；new C 0 / new H 3（N-01、N-02、N-03）；residue 8（M-01…M-05、L-01…L-03） | 未收敛（blocking 4：a1-F001/N-01、a3-F002、N-02、N-03） |
| repair-r2（commit `0cebdd6bb`） | blocking 4/4 closed（N-01/a1-F001、a3-F002、N-02、N-03）+ M-01…M-05 5/5 closed | 4 blocking + 5 MEDIUM 关闭 |
| verify-r2（commit `5573a1ac6`，fresh-context 独立复验） | 4/4 blocking closed；5/5 MEDIUM closed；new C 0 / new H 0；regressed 0；residue 6（R-01、R-02 MEDIUM；R-03…R-06 LOW） | **converged**（blocking C/H = 0） |

**Rerun delta（相对 verify-r1 与后续修复）**

- **Resolved Since Last Run**: N-01 / a1-F001（§2 窗口规则统一，595/`3c629a10…` 双侧一致）、a3-F002（无权威轮分支/首权威轮/re-anchor/三桶互斥）、N-02（allowed-delta 四类并集，84 路径 violation 0）、N-03（EAS 非循环字面钉 + T003(f) 任务）、M-01…M-05（分别随 N-03/a3-F002 与 FR-013/FR-021 闭合）。
- **New Since Last Run**: new CRITICAL 0 / new HIGH 0；新增非阻断 residue 6 条（R-01…R-06，见 §4）。
- **Regressed**: 0（verify-r2 独立复算确认旧 closed findings 未回归）。
- **Cleared backlog ≠ clean rerun**: 两条读数为真且互不替代——前轮 blocking 账 4/4 已清零，且复验轮新增经确认 C/H = 0。

## 2. Disposition 封闭词表与跨轮 stable ID 一致性

- **disposition 封闭词表**: `fixed` / `rejected` / `residue`（本报告与 `findings.jsonl` 仅使用该三值；`deferred`/`open` 等 disposition 词表属被分析特性自身的设计契约，不用于本集成 ledger）。
- **计数**: 全部 tracked finding **82** 条（R1 65 + R2 11 + R3 6）→ `fixed` **18** / `rejected` **0** / `residue` **64**（MEDIUM 41 / LOW 23）。
- **fixed (18)**:
  - confirmed HIGH 经 repair 闭合：`a1-F001`…`a1-F005`、`a3-F001`、`a3-F002`、`N-01`、`N-02`、`N-03`（其中 `a1-F001` 与 `N-01` 为同一缺陷在两轮验证中的保留 ID，均标 fixed；`a3-F001` 的后续 allowed-delta/drift-guard 缺陷由 `N-02`/`N-03` 承接并关闭）。
  - verify-r1 MEDIUM 经 repair-r2 闭合：`M-01`…`M-05`。
  - repair-r1 附带闭合 MEDIUM 3 条：`a1-F017`（FR-013 `invalid` 触发条件）、`a2-F001`（SC-003 证据映射四态）、`a3-F003`（保留 rejected 行排除出三桶）。evidence：`repair-r1.md` § Incidentally fixed MEDIUMs。
- **rejected**: 无（7 条 R1 HIGH 全部经独立验证 confirm；0 downgrade / 0 reject）。
- **residue (64)**: 未修的 MEDIUM/LOW，全部转 implement 阶段关注（非阻断；口径 `validation-and-report.md` §7 LOW/MEDIUM only → proceed with suggestions）。
- **跨轮 stable ID 一致性**:
  - R1 ID（`a1-F001`…`a1-F039`、`a2-F001`…`a2-F011`、`a3-F001`…`a3-F015`）跨轮沿用，未重编号、未复用；旧 ID 不作为新 ID 重列（`a1-F001` 残留在 R2 以新 ID `N-01` 标记同 locus 的新增/残留缺陷并显式配对，不覆盖也不改号）。
  - R2 ID：`N-01`…`N-03`（HIGH）、`M-01`…`M-05`（MEDIUM）、`L-01`…`L-03`（LOW）；R3 ID：`R-01`…`R-06`。全部键入 stable ID，与 `findings.jsonl` 逐行一一对应。
  - 已被 `fixed` 的旧 ID 不在后续轮以 New 重列；verify-r1/r2 仅对保留项给四态闭合判决。

## 3. Finding 清单（全部 82 条，stable ID 键入）

### 3.1 Fixed（18 条，blocking CRITICAL/HIGH 全部闭合）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `a1-F001` | HIGH | B | requirements.md:232-233 (FR-001) | FR-001 verbatim comparison window undefined and no durable baseline/fingerprint; SC-010 not re-computable after transient brief cleanup. — requirements.md:232-233 (FR-001), :365 (SC-010); test-evidence/verbatim-baseline.json:6-8 | `fixed` | R1 | repair-r1 + repair-r2 (paired N-01); verify-r2 §A: FR-001 three-step normalized window, §1 113/f2fdae7b..., §2 595/3c629a10... match baseline; closed. |
| `a1-F002` | HIGH | F | requirements.md:239 (FR-004) | Closed write-surface enumeration omits round.json while FR-002/FR-005/FR-010 require writing it; SC-004 conflicts on the shared object. — requirements.md:239,221,360 (FR-004/Edge/SC-004); C-05; data-model E-14 | `fixed` | R1 | repair-r1: canonical four-file collective term + round.json named in FR-004/Edge/SC-004; verify-r1 closed. |
| `a1-F003` | HIGH | F | requirements.md:258 (FR-014) | Whole-repo definition-point count MUST = 1 lacks a mechanical counting predicate and explicit spec-chain exclusion. — requirements.md:258 (FR-014), :361 (SC-005); C-21; data-model E-10/I-14/V-07; tasks T003(e) | `fixed` | R1 | repair-r1: FR-014 mechanical five-group predicate, counted surface and exclusion list; verify-r1 closed. |
| `a1-F004` | HIGH | F | requirements.md:138 (US3-1) | US3-1 allows line/range loci while FR-011/FR-013 define single-line grammar; malformed-locus attribution unpinned. — requirements.md:138 (US3-1), :252 (FR-011), :254 (FR-013); C-09; C-18 | `fixed` | R1 | repair-r1: US3-1 single-line only; invalid vs stale triggers pinned in FR-011/FR-013/C-09/C-18; verify-r1 closed. |
| `a1-F005` | HIGH | C | requirements.md:365 (SC-009) | SC-009 containment claim lacked comparison unit, derivable allowed-delta set and named structural invariants. — requirements.md:365,378 (SC-009); C-33; DoD-6; coverage row 36; T029 | `fixed` | R1 | repair-r1/r2: five elements inline; four-class allowed-delta aligned; verify-r1 closed carriage, verify-r2 closed follow-on N-02/N-03. |
| `a1-F017` | MEDIUM | C | requirements.md:253-254 (FR-013) | FR-013 enumerates only missing-digest/stale/match while FR-021 adds invalid with no trigger boundary in requirements. — requirements.md:253-254,273 (FR-013/FR-021), :358 (SC-003) | `fixed` | R1 | repair-r1 incidentally: FR-013 now pins invalid structural trigger and four-state verdicts; verify-r1 confirmed closed (a1-F004 closure). |
| `a2-F001` | MEDIUM | F | feature-ref.md:83 (SC-003) | SC-003 evidence mapping lists only three digest verdicts (match/stale/missing-digest), omitting invalid. — feature-ref.md:83; data-model.md:126,187; plan.md:17; quickstart.md:54-55 | `fixed` | R1 | repair-r1 incidentally: feature-ref/SC-003 aligned to match/stale/missing-digest/invalid four-state; verify-r1 noted alignment. |
| `a3-F001` | HIGH | F | contracts/guard-and-boundary.contract.md:16 (C-33) | C-33 allowed-delta (EAS + whole 126 spec path family) conflicts with T029/DoD-6/row36 three evidence-sink paths only. — contracts/guard-and-boundary.contract.md:16; tasks.md:23,76,260 | `fixed` | R1 | repair-r1/r2: one allowed-delta definition across SC-009/C-33/DoD-6/row36/T029/T026; verify-r1 closed, follow-on N-02/N-03 fixed repair-r2. |
| `a3-F002` | HIGH | C | contracts/ledger-records.contract.md:15 (C-11) | Contract set never defines round-N+1 representation of prior-round closed findings (fixed/rejected); C-08/C-11/C-12/C-13/C-18 joint reading conflicts. — contracts/ledger-records.contract.md:12,15,16,17; contracts/digest-and-checker.contract.md:13; tasks.md:150 | `fixed` | R1 | repair-r1/r2: carried retention, authoritative round, no-authority branch, re-anchor, disjoint delta; verify-r2 closed. |
| `a3-F003` | MEDIUM | F | contracts/ledger-records.contract.md:17 (C-13) | Retained prior rejected rows are classified Carried over by C-13 formula with no closed-disposition exclusion. — contracts/ledger-records.contract.md:15,17; contracts/digest-and-checker.contract.md:15 (C-20) | `fixed` | R1 | repair-r1 incidentally: retained rejected rows excluded from New/Carried over/Resolved; verify-r1/r2 consistent. |
| `M-01` | MEDIUM | C | contracts/guard-and-boundary.contract.md:16 (C-33) | EAS drift guard had no authoring task in T003; T029 only referenced it. — contracts/guard-and-boundary.contract.md:16; tasks.md:150,257,260 | `fixed` | R2 | repair-r2: T003 case (f) authors EAS drift guard; verify-r2 closed. |
| `M-02` | MEDIUM | F | contracts/ledger-records.contract.md:17 (C-13) | New/Resolved/Carried over buckets not declared disjoint; new fixed+match ID simultaneously New and Resolved. — contracts/ledger-records.contract.md:17; requirements.md:247; data-model I-08; quickstart S-2 | `fixed` | R2 | repair-r2: pairwise distinctions in C-13/FR-009/SC-002; verify-r2 closed. |
| `M-03` | MEDIUM | F | requirements.md:254 (FR-013) | FR-013 criterion tail still references undefined mismatch naming and omits invalid/missing-digest four-state names. — requirements.md:254 (FR-013 criterion tail); :359 (SC-003) | `fixed` | R2 | repair-r2: tail now match/stale/missing-digest/invalid four-state; verify-r2 residual grep 0; closed. |
| `M-04` | MEDIUM | E | requirements.md:274 (FR-021) | FR-021 checker duty enumeration missing repair-added C-20 checks (retained closed row, carried entry equality, rerun delta). — requirements.md:274 (FR-021); contracts/digest-and-checker.contract.md:15 (C-20) | `fixed` | R2 | repair-r2: FR-021 enumeration includes C-20 items; verify-r2 closed. |
| `M-05` | MEDIUM | C | contracts/ledger-records.contract.md:15 (C-11) | Authoritative-round freeze has no re-anchor transition; later edit makes carried fixed entry stale forever. — contracts/ledger-records.contract.md:15; contracts/digest-and-checker.contract.md:13 (C-18); C-28(b)(c) | `fixed` | R2 | repair-r2: re-anchor new valid+match entry supersedes old authority; verify-r2 closed. |
| `N-01` | HIGH | F | requirements.md:233 (FR-001) | FR-001 §2 window literal reading (597) contradicts own baseline payload/SC-010 (595) after repair-r1; two verifiers get different verdicts. — requirements.md:233,366; test-evidence/verbatim-baseline.json:8,16-18 | `fixed` | R2 | repair-r2: three-step normalized extraction rule on both sides; verify-r2 §A: §1 113/f2fdae7b..., §2 595/3c629a10..., equal baseline; closed. |
| `N-02` | HIGH | F | contracts/guard-and-boundary.contract.md:16 (C-33) | Allowed-delta omits 21 real change-set paths (wrapup records/observer); violation count=0 unsatisfiable. — contracts/guard-and-boundary.contract.md:16; requirements.md:365; tasks.md:23,37,76,257,260; test-evidence/repair-r1.md:42 | `fixed` | R2 | repair-r2: four-class union (EAS + spec path family + wrapup record families + observer instances); verify-r2: 84 paths all classified, violation 0; closed. |
| `N-03` | HIGH | C | contracts/guard-and-boundary.contract.md:16 (C-33) | EAS drift-guard pin (parse table == allowed-delta non-path-family members) is unsatisfiable (35 vs 23) or circular; no authoring task. — contracts/guard-and-boundary.contract.md:16; requirements.md:365; tasks.md:150,260 | `fixed` | R2 | repair-r2: non-circular literal 35-member pin + red on add/remove + T003(f) author task; verify-r2: closed. |

### 3.2 Residue — R1 a1（33 条：MEDIUM 26 / LOW 7，转 implement）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `a1-F006` | MEDIUM | C | requirements.md:247 (FR-010) | sampling is unconditional but scoped to zero-finding rounds; verdict biconditional, field value types and carried[].reason for open are unpinned. — requirements.md:239,244,247,296 (FR-005/FR-007/FR-010); C-14 | `residue` | R1 | 转 implement：在 owner 文档与 round.json schema 钉死 sampling/scope/passes_run 形态与 verdict 双条件。 |
| `a1-F007` | MEDIUM | C | requirements.md:243 (FR-006) | category value domain and category-to-prefix mapping undefined; two-digit sequence overflow behavior unstated. — requirements.md:243 (FR-006), :244 (FR-007), :292 (Key Entities); C-07 | `residue` | R1 | 转 implement：固定 category 封闭集/前缀映射并定义每前缀 >99 的处理。 |
| `a1-F008` | MEDIUM | C | requirements.md:266 (FR-017) | Driver behavior when analyze-reports/ or any round-NN is absent has no explicit fail/skip criterion. — requirements.md:266 (FR-017), :362 (SC-007), :218 (Edge Case) | `residue` | R1 | 转 implement：在 driver U4 验收处写明缺失即 stage 失败（与 C-04 一致）。 |
| `a1-F009` | MEDIUM | E | requirements.md:257-258 (FR-014/FR-015) | directory-governance framework-map registration duty appears only in contract/plan/tasks, not requirements. — requirements.md:257-258,267 (FR-014/FR-015/FR-018); C-21; CHK030 | `residue` | R1 | 转 implement：按 CHK030 在实现清单与验证处保留该登记义务。 |
| `a1-F010` | MEDIUM | C | requirements.md:211-212 (Edge Cases) | Malformed or non-conforming analyze-reports entries: round-number computation, error reporting and not-run vs corrupted distinction undefined. — requirements.md:211-212,236,247,273 (Edge/FR-002/FR-010/FR-021) | `residue` | R1 | 转 implement：在 owner 文档/checker 明确非 round-NN 条目处理与损坏报错。 |
| `a1-F011` | MEDIUM | E | requirements.md:272-273 (FR-020/FR-021) | FR-021 checker validation omits round.json required fields and C/H validation field validation; field keys for conclusion/basis unpinned. — requirements.md:244,247,272-273,356 (FR-007/FR-010/FR-020/FR-021/SC-001) | `residue` | R1 | 转 implement：checker 增补 round.json 与 C/H 条件字段校验（对齐 C-20 枚举）并钉键名。 |
| `a1-F012` | MEDIUM | B | requirements.md:246 (FR-009) | Same-finding cross-round identity rule lacks a decidable predicate; global uniqueness scope (spec-dir vs repo) undefined. — requirements.md:243,246,214 (FR-006/FR-009/Edge) | `residue` | R1 | 转 implement：在 owner 文档定义 same-finding 判定规则与 ID 唯一性范围。 |
| `a1-F013` | MEDIUM | C | requirements.md:244-245 (FR-007/FR-008) | No legal-combination constraint for status x disposition; residue+fixed / new+fixed legality unstated. — requirements.md:244-245 (FR-007/FR-008); C-08/C-10/C-12 | `residue` | R1 | 转 implement：在 C-08/C-10 或 owner schema 明确允许组合与非法判失败。 |
| `a1-F014` | MEDIUM | B | requirements.md:245 (FR-008) | C/H-only round trigger undefined, whether round 1 can be c-h-only unstated, and gate consumer/refusal output unnamed. — requirements.md:245,247,357 (FR-008/FR-010/SC-002) | `residue` | R1 | 转 implement：定义 mode 触发条件、round 1 适用性与门禁拒绝输出。 |
| `a1-F015` | MEDIUM | F | requirements.md:356 (SC-001) | SC-001 minimal-required-field list omits status and round required by FR-007 and Key Entities. — requirements.md:244,291,356 (FR-007/Key Entities/SC-001) | `residue` | R1 | 转 implement：SC-001/guard 字段断言与 FR-007 最小字段集对齐（含 status/round）。 |
| `a1-F016` | MEDIUM | B | requirements.md:237 (FR-003) | Report main table and ledger record-set consistency lacks comparison-unit definition (ID-set vs per-field equality). — requirements.md:237,356 (FR-003/SC-001) | `residue` | R1 | 转 implement：在 SC-001/guard 明确为逐字段一致或 ID 集合一致。 |
| `a1-F018` | MEDIUM | C | requirements.md:252-253 (FR-012/FR-013) | Digest/ledger cross-consistency undefined: orphan entries, entries for non-fixed findings, cross-round borrowing/merging. — requirements.md:252-253,295 (FR-012/FR-013/Key Entities); C-16/C-18 | `residue` | R1 | 转 implement：owner/checker 明确孤儿与非 fixed 条目处置。 |
| `a1-F019` | MEDIUM | C | requirements.md:273 (FR-021) | --round two-digit grammar/default, empty analyze-reports behavior, round-1 check skipping and mode source unstated. — requirements.md:273,245 (FR-021/FR-008) | `residue` | R1 | 转 implement：钉死 --round 语法、默认值及 round 1 检查集。 |
| `a1-F020` | MEDIUM | C | requirements.md:273 (FR-021) | --repo default ancestor resolution failure (exit 2 vs cwd) and worktree/symlink resolution behavior unstated. — requirements.md:273 (FR-021) | `residue` | R1 | 转 implement：明确 --repo 缺省失败即 exit 2 及 worktree 解析规则。 |
| `a1-F021` | MEDIUM | B | requirements.md:273 (FR-021) | --json structured output schema and verdict-to-exit-code mapping not defined in requirements. — requirements.md:273,358 (FR-021/SC-003); C-19 | `residue` | R1 | 转 implement：在 owner/checker 钉 --json 键集与各失败态退出码。 |
| `a1-F022` | MEDIUM | B | requirements.md:262 (FR-016) | Guard check that recorded coverage command args are parseable is ambiguous (real invocation vs argparse static parse; non-exit-2 vs valid result). — requirements.md:262,361 (FR-016/SC-006); CHK026 | `residue` | R1 | 转 implement：在 FR-016/guard 明确解析方式与通过判据。 |
| `a1-F023` | MEDIUM | C | requirements.md:272 (FR-020) | Existing guard assertions MUST NOT be weakened lacks operational criterion and named protected guard set/baseline owner. — requirements.md:69,262,272,363 (约束/FR-016/FR-020/SC-008); CHK027/CHK032 | `residue` | R1 | 转 implement：点名受保护守卫集合与比较方式（测试名/断言/失败名基线）。 |
| `a1-F024` | MEDIUM | C | requirements.md:272 (FR-020) | FR-020 red/green guard clusters lack per-cluster expected verdicts, negative cases, and determinism/offline criteria. — requirements.md:272,363 (FR-020/SC-008); CHK031 | `residue` | R1 | 转 implement：在守卫任务中逐簇列预期红/绿与确定性判据。 |
| `a1-F025` | MEDIUM | E | requirements.md:359 (SC-004) | FR-020 mandatory guard list has no read-only-boundary case although SC-004 cites guard output and before/after diff. — requirements.md:238,272,359,363 (FR-004/FR-020/SC-004/SC-008) | `residue` | R1 | 转 implement：补只读边界（前后 diff/写面）守卫用例。 |
| `a1-F026` | MEDIUM | C | requirements.md:258 (FR-015) | FR-015 minimal pointer addition does not list existing pinned literals to preserve or whether sentences may be rewritten. — requirements.md:258,360 (FR-015/SC-005); CHK024 | `residue` | R1 | 转 implement：在指针加法改动处核对既有钉值并仅追加指针。 |
| `a1-F027` | MEDIUM | B | requirements.md:257 (FR-014) | Consumer-surface list may not be exhaustive and summary+pointer vs rule-table restatement lacks a mechanical criterion. — requirements.md:257,360 (FR-014/SC-005); CHK023 | `residue` | R1 | 转 implement：确定消费面清单并使用 FR-014 机械定义点谓词校验。 |
| `a1-F028` | MEDIUM | F | requirements.md:399 (Clarifications Q&A) | Stale-form clearing scope count conflicts: requirements says 6 analyze surfaces / 3 per-tool copies vs detail 7 surfaces / 4 per-tool copies. — requirements.md:75,399; feature detail:39,71; CHK025 | `residue` | R1 | 转 implement：以实测 7 文件 / 4 per-tool 副本为准统一计数口径（与 plan/research 一致）。 |
| `a1-F029` | MEDIUM | E | requirements.md:267 (FR-018) | FR-018 lists init copy paths as templates/skills/shared, omitting scripts/python checker mirror. — requirements.md:267,273,328 (FR-018/FR-021/RS-005); CHK035 | `residue` | R1 | 转 implement：将 scripts 复制面纳入 FR-018/RS-005 与 fresh-init 断言。 |
| `a1-F030` | MEDIUM | B | requirements.md:266 (FR-017) | Driver wording acceptance boundaries (non-log-only, MUST NOT restate schema) lack banned-phrase/negative-assertion list and mechanical check. — requirements.md:74,266,362 (现状锚点/FR-017/SC-007); CHK029 | `residue` | R1 | 转 implement：以禁用短语/指针断言实现去 log-only 文本验收。 |
| `a1-F031` | MEDIUM | C | requirements.md:267-268 (FR-018/FR-019) | No-new-drift baseline, owner-alignment and existing-spec-dir-unchanged lack decidable predicates. — requirements.md:267-268,362 (FR-018/FR-019/SC-007); CHK036 | `residue` | R1 | 转 implement：以 diff/path 检查与含 owner 指针断言固定判据。 |
| `a1-F032` | MEDIUM | B | requirements.md:274 (FR-022) | Segmented-run boundary checkability ambiguous: changeset path check vs run-record check and two-slot full-run exclusion. — requirements.md:274,364 (FR-022/SC-009); CHK033 | `residue` | R1 | 转 implement：在审查/预算记录中明确判读面与排除范围。 |
| `a1-F033` | LOW | C | requirements.md:238 (FR-004) | Read-only proof carrier/format and re-run obligation after persistence writes undefined. — requirements.md:238,308,219,359 (FR-004/A-07/Edge/SC-004); CHK020 | `residue` | R1 | 转 implement：将 proof 读数落盘并写明落盘后是否复跑。 |
| `a1-F034` | LOW | B | requirements.md:252-253 (FR-012/FR-013) | after_text/sha256 comparison semantics leave newline stripping (
 vs 
), non-UTF-8 handling and recomputation wording under-specified. — requirements.md:252-253,295 (FR-012/FR-013/Key Entities); CHK015 | `residue` | R1 | 转 implement：owner/checker 钉死行终止符去除与编码错误处理。 |
| `a1-F035` | LOW | B | requirements.md:252 (FR-012) | digest.json round value type ambiguous: integer vs two-digit zero-padded string. — requirements.md:247,252,304,295 (FR-010/FR-012/A-03/Key Entities) | `residue` | R1 | 转 implement：在 owner schema 明确 digest/round.json 的 round 类型。 |
| `a1-F036` | LOW | B | requirements.md:274 (FR-022) | FR-022 restates test-budget owner rule text; OSOT pointer-not-copy tension. — requirements.md:274,258,275 (FR-022/FR-015/FR-023); CHK034 | `residue` | R1 | 转 implement：保留指针摘要，避免规则正文复制漂移。 |
| `a1-F037` | LOW | B | requirements.md:275 (FR-023) | Bilingual core-concept scope, applicability to human-facing outputs and dated measurement format/locus unspecified. — requirements.md:275,365 (FR-023/SC-010); CHK038 | `residue` | R1 | 转 implement：在 owner 页范围与日期格式按 FR-023 对齐。 |
| `a1-F038` | LOW | C | requirements.md:275 (FR-023) | not-run-docs-only stage fact embedded as FR; RS-002 argparse sole interface source lacks re-adjudication condition. — requirements.md:275,325,316 (FR-023/RS-002/A-15); CHK040 | `residue` | R1 | 转 implement：以实测命令接口为准并在后续文档型阶段沿用读数。 |
| `a1-F039` | LOW | F | requirements.md:344-346 (Execution Premises) | EP table records EP-004/EP-006 unverified while plan measured them verified; snapshot not marked dated. — requirements.md:337,344,346; CHKQ:7,94 (CHK039) | `residue` | R1 | 转 implement：以 plan 阶段 EP 实测表为准并标注 requirements 表为 dated snapshot。 |

### 3.3 Residue — R1 a2（10 条：MEDIUM 6 / LOW 4，转 implement）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `a2-F002` | MEDIUM | F | data-model.md:174 (I-11) | I-11 lists out-of-range as stale trigger (5 failure forms) while saying four conditions all true -> match; fixture matrix omits out-of-range. — data-model.md:174,187; plan.md:17; research.md:126 | `residue` | R1 | 转 implement：统一 stale 条件计数并在 V-03 stale fixture 增越界用例。 |
| `a2-F003` | MEDIUM | F | research.md:5 (header range claim) | research.md body labels only M-01..M-09 and C-D1..C-D4; plan claims M-01..M-10 and C-D1..C-D5 come from research.md. — research.md:5,10,17,62,96,111; plan.md:53,72,152,399 | `residue` | R1 | 转 implement：在 research.md 补 M-10/C-D5 或更正 plan 引用来源为 research-measurements.txt。 |
| `a2-F004` | LOW | F | plan.md:376 (Inherited Blockers) | Plan says six candidate detail files but only five exist (105 has no standalone detail). — plan.md:371,376,383; research.md:112 | `residue` | R1 | 转 implement：将 plan 读数改为五份详情。 |
| `a2-F005` | MEDIUM | B | quickstart.md:44 (S-3 command) | S-1 defines <spec-dir> as full path while S-3 writes --spec-dir .specify/specs/<spec-dir>, producing duplicated prefix. — quickstart.md:11,16,18,23,44 | `residue` | R1 | 转 implement：统一 S-3 占位符为 <spec-dir> 或示例路径一次。 |
| `a2-F006` | MEDIUM | C | data-model.md:97 (E-8 carried) | carried[].reason value for disposition open unspecified; whether carried includes open findings unstated. — data-model.md:47,50,56-61,97,168; quickstart.md:30-31 | `residue` | R1 | 转 implement：在 schema 明确 open 时 reason 可省略/空串及 carried 行集合。 |
| `a2-F007` | LOW | F | plan.md:358 (EP-003 row) | EP-003 attributes run-tests --help / --names-out / --full baseline to research.md M-09, which contains none of them. — plan.md:358; research.md:111-119 | `residue` | R1 | 转 implement：补 recorded measurement 或更正 EP-003 证据指针。 |
| `a2-F008` | MEDIUM | F | data-model.md:134 (E-12 stale_form) | Term "7 analyze surfaces" refers to two different sets (7 document surfaces vs 7 stale-form files). — research.md:10-16,17-22; plan.md:19,124,130; data-model.md:134,179 | `residue` | R1 | 转 implement：分别命名两个集合并钉计数口径。 |
| `a2-F009` | LOW | F | plan.md:80 (Constitution Check XVI) | Constitution Check XVI mixes C-D3 (untouched baseline) and C-D4 (constraint) with in-place-corrected differences. — plan.md:80; research.md:62,96 | `residue` | R1 | 转 implement：分开表述已纠正差异与既有基线/约束。 |
| `a2-F010` | LOW | F | plan.md:192 (Structure Decision) | Structure Decision lumps four per-tool copies into new-file surface while EAS marks them modify (only two mirrors create). — plan.md:192,214-233 (esp. 215,217,223-226) | `residue` | R1 | 转 implement：按 EAS create/modify 标注分别陈述。 |
| `a2-F011` | MEDIUM | C | data-model.md:175 (I-12) / quickstart.md:21 | Zero-finding round digest.json/round.json minimal schema (schema_version/round) absent in example and V-13 assertion. — data-model.md:75-77,175,197; quickstart.md:21-22 | `residue` | R1 | 转 implement：零 finding fixture 断言补 schema_version/round。 |

### 3.4 Residue — R1 a3（12 条：MEDIUM 7 / LOW 5，转 implement）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `a3-F004` | MEDIUM | C | contracts/ledger-records.contract.md:12 (C-08) | C-08 C/H validation block names no JSON keys for conclusion/basis; checker cannot mechanically validate conditional block. — contracts/ledger-records.contract.md:12; contracts/digest-and-checker.contract.md:15 (C-20); tasks.md:150 | `residue` | R1 | 转 implement：owner schema 钉 C/H 验证块键名并纳入 checker 最小字段校验。 |
| `a3-F005` | MEDIUM | C | contracts/ledger-records.contract.md:18 (C-14) | C-14 round.json scope/passes_run/sampling lack value types/vocabulary; sampling defined only for zero-finding rounds yet required every round. — contracts/ledger-records.contract.md:18,32; tasks.md:150,177 | `residue` | R1 | 转 implement：round.json schema 钉类型、pass 词表与 sampling 非零轮语义。 |
| `a3-F006` | LOW | B | contracts/digest-and-checker.contract.md:11 (C-16) | C-16 digest "round": <NN> type ambiguous (two-digit string vs C-14 integer). — contracts/digest-and-checker.contract.md:11; contracts/ledger-records.contract.md:18 (C-14) | `residue` | R1 | 转 implement：统一 digest.json 与 round.json 的 round 类型。 |
| `a3-F007` | MEDIUM | F | contracts/owner-and-wiring.contract.md:16 (C-26) | C-26 omits shared/definitions/framework-map.md and mirror; C-27 omits .specify/scripts/python/analyze-report-check.py live copy. — contracts/owner-and-wiring.contract.md:5,11,16,17; contracts/digest-and-checker.contract.md:14; tasks.md:204,233,234 | `residue` | R1 | 转 implement：分发/镜像清单按 T022/T023 与 EAS 补齐。 |
| `a3-F008` | MEDIUM | C | contracts/digest-and-checker.contract.md:14 (C-19) | C-19/C-20 require structured --json verdict but pin no JSON schema (keys, per-ID verdict map, error representation). — contracts/digest-and-checker.contract.md:14,15; tasks.md:191 | `residue` | R1 | 转 implement：owner/checker 钉 --json 输出 schema 与退出码映射。 |
| `a3-F009` | MEDIUM | C | contracts/digest-and-checker.contract.md:13 (C-18) | Checker outcome undefined when digest.json missing/unparseable while ledger declares fixed: missing-digest (exit 1) vs exit 2 precedence unstated. — contracts/digest-and-checker.contract.md:13,14,15; tasks.md:150 | `residue` | R1 | 转 implement：明确缺/损坏 digest 文件的退出码优先级并加 fixture。 |
| `a3-F010` | LOW | C | contracts/ledger-records.contract.md:11 (C-07) | ID grammar ^[A-Z]-\d{2}$ with per-prefix 99 cap has no overflow rule across heavy rounds. — contracts/ledger-records.contract.md:11; contracts/digest-and-checker.contract.md:15 | `residue` | R1 | 转 implement：定义序号溢出策略或放宽校验规则。 |
| `a3-F011` | LOW | F | tasks.md:262 (T031) | T031 example smoke command starts with SPECKIT_PYTHON=VAR assignment while record format bans leading VAR=value. — tasks.md:262; contracts/guard-and-boundary.contract.md:14 (C-31) | `residue` | R1 | 转 implement：示例命令改为无前置赋值的 wrapper 记录形态。 |
| `a3-F012` | LOW | F | tasks.md:280 (Phase Dependencies) | Phase 10 narrative chain implies T028 precedes T029-T031, but blockedBy tags encode no such edges. — tasks.md:259-262,280 | `residue` | R1 | 转 implement：补 blockedBy 或修正叙事链。 |
| `a3-F013` | LOW | F | tasks.md:297 (Within Each Story) | Stated green-claim sequence (run story tests then claim) mismatches actual green tags on author/fix tasks. — tasks.md:150,161,163,178,192,207,297 | `residue` | R1 | 转 implement：绿点认领位置或叙述文本对齐。 |
| `a3-F014` | MEDIUM | E | tasks.md:150 (T003) | T003 guard task omits red counterexamples for dup-id, missing reason, residue gap, prior-ID loss, missing carrier files. — tasks.md:150; contracts/guard-and-boundary.contract.md:11 (C-28); C-04/C-07/C-08/C-10/C-12/C-20 | `residue` | R1 | 转 implement：在守卫用例补上列负例红断言。 |
| `a3-F015` | MEDIUM | F | contracts/owner-and-wiring.contract.md:13 (C-23) | C-23/C-27/C-29/C-05 containment/stability claims do not name baseline referent or comparison unit themselves. — contracts/owner-and-wiring.contract.md:13,17; contracts/guard-and-boundary.contract.md:12,13,16; contracts/persistence-carrier.contract.md:15 | `residue` | R1 | 转 implement：各声明补 C-33 指针或内联基线/比较单元。 |

### 3.5 Residue — verify-r1（3 条：LOW 3，转 implement）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `L-01` | LOW | C | requirements.md:258 (FR-014) | FR-014 counted surface is git ls-files (index only); freshly created untracked owner page yields 0 hits until staged. — requirements.md:258; tasks.md:150 (T003(e)) | `residue` | R2 | 转 implement：记录/测试时 owner 页先入索引或明确跟踪前提。 |
| `L-02` | LOW | B | requirements.md:361 (SC-005) | SC-005 restates FR-014 exclusion list and five-group shorthand instead of pointer-only (drift risk). — requirements.md:361 (SC-005); :258 (FR-014) | `residue` | R2 | 转 implement：SC-005 可保持与 FR-014 逐字一致或改指针引用。 |
| `L-03` | LOW | C | contracts/owner-and-wiring.contract.md:11 (C-21) | C-21 summary of excluded surfaces omits docs/reference/history/** and feedback/** from FR-014 exclusion list. — contracts/owner-and-wiring.contract.md:11 (C-21); requirements.md:258 (FR-014) | `residue` | R2 | 转 implement：C-21 摘要补两项或保持指针不枚举。 |

### 3.6 Residue — verify-r2（6 条：MEDIUM 2 / LOW 4，转 implement）

| ID | Severity | Category | Artifact | Claim / Locus | Disposition | Round | Evidence / Suggested handling |
|---|---|---|---|---|---|---|---|
| `R-01` | MEDIUM | C | requirements.md:233 (FR-001); contracts/ledger-records.contract.md:15 (C-11); contracts/digest-and-checker.contract.md:13 (C-18) | No-authority branch lacks discriminator between carried unverified entry and newly supplied valid+match entry when byte-identical. — C-11:15; C-18:13; FR-009 | `residue` | R3 | 转 implement：owner 定义补交条目身份测试或 marker 字段。 |
| `R-02` | MEDIUM | C | contracts/digest-and-checker.contract.md:13 (C-18) | unverified marker storage shape unspecified (extra key vs output-side annotation) while C-16 fixes entry to three keys. — C-18:13; contracts/digest-and-checker.contract.md:11 (C-16) | `residue` | R3 | 转 implement：owner 钉 unverified marker 落点与 digest.json schema。 |
| `R-03` | LOW | C | contracts/guard-and-boundary.contract.md:16 (C-33) | Class 3 wrapup provenance parenthetical omits close-out receipt writer; directory-family enumeration still classifies 19 paths. — C-33:16; requirements.md:365 (SC-009); artifact-commit-step.md:95-98 | `residue` | R3 | 转 implement：文档措辞可补 close-out receipt 来源（非路径分类缺陷）。 |
| `R-04` | LOW | C | contracts/ledger-records.contract.md:15 (C-11) | C-11 defines authority round as "首次" while C-18 re-anchor makes that round a new authority; wording precision only. — C-11:15; C-18:13 | `residue` | R3 | 转 implement：措辞改为首个/当前权威轮并保留 re-anchor 取代语义。 |
| `R-05` | LOW | F | contracts/ledger-records.contract.md:14 (C-10) | C-10 fixed MUST carry C-18 checked digest vs C-11 no-entry branch missing-digest; not cross-referenced. — C-10:14; C-11:15; C-18:13 | `residue` | R3 | 转 implement：加交叉引用澄清 declared fixed != counted fixed/Resolved。 |
| `R-06` | LOW | F | test-evidence/verbatim-check.txt:9-12 | Dated verbatim-check note describes method as stripped of surrounding newlines instead of citing FR-001 three-step rule; semantically compatible (113/595). — test-evidence/verbatim-check.txt:9-12 (dated 2026-12-16) | `residue` | R3 | 转 implement：保留 dated record 或下次复算时引用 FR-001 规则。 |

## 4. Residue 清单（转 implement，非阻断）

全部 residue 均为未修 MEDIUM/LOW；本步不改制品，交付 implement 阶段按各条 suggestion 处置（口径 `validation-and-report.md` §7：LOW/MEDIUM only → proceed with suggestions）。

| 来源组 | MEDIUM | LOW | 合计 | IDs |
|---|---:|---:|---:|---|
| R1 · a1 | 26 | 7 | 33 | M: `a1-F006`…`a1-F016`, `a1-F018`…`a1-F032`; L: `a1-F033`…`a1-F039` |
| R1 · a2 | 6 | 4 | 10 | M: `a2-F002`, `a2-F003`, `a2-F005`, `a2-F006`, `a2-F008`, `a2-F011`; L: `a2-F004`, `a2-F007`, `a2-F009`, `a2-F010` |
| R1 · a3 | 7 | 5 | 12 | M: `a3-F004`, `a3-F005`, `a3-F007`, `a3-F008`, `a3-F009`, `a3-F014`, `a3-F015`; L: `a3-F006`, `a3-F010`…`a3-F013` |
| verify-r1 · R2 | 0 | 3 | 3 | L: `L-01`, `L-02`, `L-03` |
| verify-r2 · R3 | 2 | 4 | 6 | M: `R-01`, `R-02`; L: `R-03`, `R-04`, `R-05`, `R-06` |
| **合计** | **41** | **23** | **64** | 逐条 claim / artifact / 建议见 §3.2–§3.6 与 `findings.jsonl` |

> 逐条字段（id / severity / category / artifact / locus / claim / disposition / round / evidence 或 suggestion）以 `test-evidence/analyze/findings.jsonl` 为机器可读真源；本报告表格与之逐行对应。

## 5. Coverage / Checklist / Feature Linkage / Constitution 读数

| 面 | 读数 |
|---|---|
| Requirements（a1 域） | 23 FR（每条携带 `**可复算判据**`，23/23）、10 SC（Path final 3 / supporting 7）、7 US、14 Edge Cases、15 A、8 RS、6 EP、14 Q；域内无未映射 FR |
| Contracts（a3 域） | 5 份契约、33 条款连续唯一（C-01…C-06, C-07…C-15, C-16…C-20, C-21…C-27, C-28…C-33）；trace 表与条款正文一致 |
| Tasks（a3 域） | 32 行 T001…T032 连续；依赖 DAG 无环；23 FR 每项至少 1 任务；33 `[green:]` 每条款恰一次 |
| Coverage accounting | `account-clause-coverage.py`：claimed clauses 33；FR 23/23；uncovered beyond baseline 0；status ok |
| Checklist accountability（H） | `checklists/requirements.md` 17/17 `[x]`（0 unchecked / 0 `[Gap]`）；`requirements-quality-2026-12-16.md` 40 项未勾、4 个 `[Gap]` 全部 raised：CHK005→`a1-F006`、CHK007→`a1-F007`、CHK028→`a1-F008`、CHK030→`a1-F009`；unchecked 4 + unraised 0 + undispositioned 0 → gate-blocking residual **0** |
| Feature linkage（G） | 0 findings：Feature ID/Name 一致（126 / Analyze Report Persistence）；`features.md:137` 与详情状态一致为 `Planned`；绑定 126 保持（A-10 复扫） |
| Feature registry 实测读数（2026-12-23） | `.specify/features.md:7` **Total Features = 121**；126 行 `Planned`；`.specify/features/126-analyze-report-persistence.md` `Status: Planned`；analyze 不迁移状态、未改 registry 两载体（brief 前提「130」与仓库实测不符，按仓库实测 121 纠正，未改盘） |
| Constitution alignment（D） | a3 逐条核对高相关 MUST 原则（IV/VII/XI/XIV/XVI/XVII/XX/XXIV/XXV/XXVI）未发现冲突；0 CRITICAL；无宪法冲突 finding |

## 6. 门与验证波读数（完整捕获见 `test-evidence/analyze-gates.txt`）

| 门 / 读数 | 结果 |
|---|---|
| merged-report 一致性门（blocking C/H 复核） | **pass**：`findings.jsonl` 82 行 / 82 唯一 ID；fixed 18（HIGH 10 + MEDIUM 8）/ rejected 0 / residue 64（MEDIUM 41 + LOW 23）；全部 HIGH 均 `fixed`；blocking CRITICAL/HIGH = **0**；本报告逐行覆盖全部 82 ID |
| `validate-requirements.py` | status **ok**；0 error / 0 warning；scanned 402 lines / 33 definition rows / 0 shared strings；6 项检查（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker）全 pass |
| `clause_extract.py contracts/*.md` | 5 文件全部 `form=md-bold-closed`；条款 5+6+9+7+6 = **33** 连续 C-01…C-33；rc 0 |
| `account-clause-coverage.py --spec-dir` | status **ok**；claimed clauses 33；FR claimed 23/23；uncovered beyond baseline 0；0 error / 1 warning（`clause-unparsable` 103 文件，全仓既有基线类，非本特性回归） |
| `pre-analyze-check.py --stage analyze` | 该脚本只定义 requirements / plan / tasks 三个阶段算子，**无 analyze 阶段算子** → `--stage analyze` 以 usage error **exit 2** 记录为工具覆盖读数（非阻断；与 checklist 阶段 / 124 / 125 先例同型） |
| Verifier dispatch 行（`analyze.jsonl`） | 4 条 `row_type: verifier-dispatch`：`verify-h1`（5 sent → 5 confirm）、`verify-h2`（2 sent → 2 confirm）、`verify-r1`、`verify-r2`（closure re-verify）；均 `outcome=verdict` / `cause=na` / `fallback=na`；fallback 率 = 0/4 = 0 |
| 验证波汇总 | R1 独立验证：sent 7 / confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7）；closure 复核：verify-r1（5/7 closed → 未收敛）→ repair-r2 → verify-r2（4/4 blocking closed, 5/5 MEDIUM closed, new C/H 0, regressed 0） |

**verifier-dispatch 时间读数说明**: `verify-h1`/`verify-h2`/`verify-r1`/`verify-r2` 的派发起点未单独捕获；`analyze.jsonl` 中 `wall_clock_start` 取上一提交时间，`elapsed` 为「验证产物落盘 mtime − 上一提交时间」的上界代理（`elapsed_basis` 明示），`events_since_verdict` 记 `not_recorded`（无派发事件流持久化），不虚构精确测量值。4 条均在 12 分钟墙钟上限内返回 verdict。

## 7. Systemic Observations（聚合，不抬高单行 severity）

- **Schema / CLI 边界欠指定簇**：`a1-F006`、`a1-F010`、`a1-F011`、`a1-F018`、`a1-F019`、`a1-F020`、`a1-F021`、`a2-F006`、`a2-F011`、`a3-F004`、`a3-F005`、`a3-F008`、`a3-F009`——字段类型/键名/退出码边界集中缺失，implement 阶段应一次性在 owner 文档与 checker 契约中钉死。
- **跨轮生命周期与身份规则簇**：`a1-F012`、`a1-F013`、`a1-F014`、`a3-F010`、`L-01`、`R-01`、`R-02`、`R-04`、`R-05`——closed-row 主干虽已由 repair-r1/r2 钉死，但身份判别、unverified marker 形态、溢出/组合合法性仍需在 implement 的 owner 文档收敛。
- **守卫与验收判据簇**：`a1-F022`、`a1-F023`、`a1-F024`、`a1-F025`、`a1-F030`、`a1-F031`、`a3-F014`、`R-06`——守卫强度/负例/基线冻结/确定性判据在需求文本中弱于计划；implement 需以具体测试名与失败基线补足。
- **交付/镜像/文案一致性簇**：`a1-F027`、`a1-F028`、`a1-F029`、`a2-F003`、`a2-F005`、`a2-F008`、`a3-F007`、`a3-F011`、`R-03`——7 面/4 副本口径、scripts 复制面、framework-map 登记、research 标签、quickstart 占位符等；多为 LOW/MEDIUM 文档精度，不影响实现方向。
- **Constitution / containment 表述簇**：`a1-F032`、`a1-F036`、`a3-F015`、`L-02`、`L-03`、`R-03`——指针式摘要与封闭性声明表述残余；C-33 主干已可判定。

## 8. Metrics

- **检测总量（R1 原始）**: 65 条（a1 39：0C/5H/27M/7L；a2 11：0C/0H/7M/4L；a3 15：0C/2H/8M/5L）→ C 0 / H 7 / M 42 / L 16。
- **全轮 tracked IDs**: **82**（R1 65 + R2 11 + R3 6）；级别分布 H 10 / M 49 / L 23（CRITICAL 0）。
- **Disposition**: `fixed` **18**（HIGH 10 + MEDIUM 8）· `rejected` **0** · `residue` **64**（MEDIUM **41** / LOW **23**）。
- **收敛**: blocking CRITICAL/HIGH = **0**；new C 0 / new H 0（verify-r2）；regressed 0；convergence verdict = **converged**。
- **验证**: R1 独立验证 sent 7 → confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7）；closure 复验 2 轮（verify-r1 → verify-r2）；fallback 率 0/4 = 0。
- **覆盖**: 23 FR / 10 SC（3 final）；5 contracts / 33 clauses；32 tasks / 33 green claims；CHKQ 4 `[Gap]` 全 raised；checklist 欠账 0。

## 9. 限制、披露与异常

- **只读整合**: 本步不改 requirements/plan/contracts/data-model/tasks/review 内容，不改代码，不迁移 feature 状态；仅新增 `test-evidence/analyze/{merged-report.md,findings.jsonl}`、`test-evidence/analyze.jsonl`、`test-evidence/analyze-gates.txt` 与 Wrap-up 记账。
- **输入记录中的异常 / caveats**: 各输入 findings / verify / repair 文件 `## Anomalies` 均记「未发现异常」；verify-h1 记录的 a1-F003 读数笔误（round.json 12→11 字段）已由 repair-r1 更正；verify-h2 的记录笔误（a3-F001 grep 行号）不影响结论；repair-r1/r2 均无 ANOMALY。本整合未发现需上抛的异常。
- **本整合对 brief 前提的两处纠正（披露）**:
  1. brief 写「Total Features 130 不变」——仓库实测 `.specify/features.md:7` 为 **Total Features 121**、126 行 `Planned`（两载体均未改）；以实测 121 为准。
  2. brief fixed 列举含 `a3-F003` 但未列 `a1-F017`、`a2-F001`——`repair-r1.md` 明确三条 MEDIUM 均为附带闭合（incidentally fixed），证据一致，故三条统一记 `fixed` 并披露（见 §2）。
- **未闭合残差**: 64 条 MEDIUM/LOW（§4）为非阻断，按口径转 implement；其中 `R-01`/`R-02` 为 verify-r2 唯一 2 条 MEDIUM 残留（字节相同条目判别与 `unverified` marker 存储形态），建议 implement 首轮 owner 文档优先收敛。
- **下一步（建议，未自动应用）**: 直接进入 implement 阶段；按 `tasks.md` T001…T032 顺序执行，并把 §4 residue 作为实现期关注清单。

