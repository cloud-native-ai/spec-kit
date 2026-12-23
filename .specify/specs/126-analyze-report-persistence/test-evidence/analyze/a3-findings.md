# analyze-a3 findings — 126-analyze-report-persistence

- line / run / package: `126-analyze-report-persistence` / `r20261216T075255Z-126a` / `analyze-a3` (analyze round 1, bounded read-only）
- date: 2026-12-16
- read domain: `.specify/specs/126-analyze-report-persistence/contracts/` (5 files, C-01..C-33), `.specify/specs/126-analyze-report-persistence/tasks.md`, `.specify/constitution.md`
- method owner read: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- boundary: G (feature registry), H (`checklists/*.md`), I (`plan.md` `## Decision Tensions`) lie outside this package's read domain and are NOT judged here; no finding below relies on out-of-domain content. `cross-domain` mentions are informational only.
- mechanical checks (all clean, reproducible): 33 clauses continuous/unique (C-01..C-06, C-07..C-15, C-16..C-20, C-21..C-27, C-28..C-33); 33 `[green:]` task-row tags each clause claimed exactly once, clause-ordered per task; 32 rows T001..T032 sequential; all `[blockedBy:]` targets exist, point forward, DAG acyclic; 23 FRs carried by ≥1 task; all 5 contract trace tables match their clause bodies; constitution MUST principles IV/VII/XI/XIV/XVI/XVII/XX/XXIV/XXV/XXVI checked — no D (constitution conflict) finding.

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 2 |
| MEDIUM | 8 |
| LOW | 5 |
| **Total** | **15** |

---

## a3-F001
- **severity**: HIGH
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md:16` (C-33)
- **claim**: C-33's allowed-delta set (EAS members ∪ all files under `.specify/specs/126-analyze-report-persistence/`) and tasks.md T029 / DoD-6 / Plan-Derived-Coverage row 36 (EAS members ∪ 3 evidence-sink paths only, everything else = violation) impose mutually exclusive criteria on the same shared object — membership of non-EAS files under the 126 spec dir in the allowed delta set.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md:16`
  - `.specify/specs/126-analyze-report-persistence/tasks.md:260` (T029)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:23` (DoD-6)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:76` (row 36)
- **evidence**:
  - C-33: "**允许差异集** = `plan.md` § Expected Artifact Set 的具名成员 ∪ 路径族「126 spec 产物/证据类」（`.specify/specs/126-analyze-report-persistence/` 下全部文件）"
  - T029: "classify every path as Expected Artifact Set member / evidence sink class (`.specify/specs/126-analyze-report-persistence/test-evidence/`, `.specify/specs/126-analyze-report-persistence/notes/`, `.specify/specs/126-analyze-report-persistence/coverage-baseline.txt`) / violation; assert violation count = 0"
  - row 36: evidence-sink (class) enumerates the same three paths; DoD-6: "变更集 ⊆ Expected Artifact Set ∪ 证据落点类"
  - `grep -n 'tasks\.md' tasks.md` shows `tasks.md` has no row in the 35-member Expected Artifact Set table (only Prerequisites:7, GATE-3:31, T006:162); checking off T001..T032 itself modifies `tasks.md`, which T029 would classify as `violation` while C-33 allows it (likewise `checklists/`, `checkpoints/` under the 126 spec dir).
- **propagation_surface**: `tasks.md` T029 scope-closure audit → `verification.md` § Scope readings / scope-closure gate

## a3-F002
- **severity**: HIGH
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:15` (C-11)
- **claim**: The contract set never defines how a prior-round closed finding (`disposition: "fixed"` or `"rejected"`) is represented in round N+1, although C-11 requires every prior-round ID to appear in the N+1 ledger, and the joint reading of C-08/C-11/C-12/C-13/C-18 yields conflicting outcomes for a previously fixed ID.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:15` (C-11)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:12` (C-08)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:16` (C-12)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:17` (C-13)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:13` (C-18)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003(b))
- **evidence**:
  - C-11: "上一轮 ledger 的每个 ID MUST 在第 N+1 轮 ledger 出现（MUST NOT 静默删除旧 ID；误报以 `rejected` + 理由保留历史）"
  - C-08: "`status`（封闭集 `new`/`carried`/`residue`，表示本轮来源）"; C-11: "MUST NOT 作为 New 列出"; C-12 sanctions `residue` only for prior open `MEDIUM`/`LOW` in a C/H-only round.
  - C-18: "对声明 `disposition: "fixed"` 的每个 ledger ID，检查器 MUST 要求 `digest.json` `entries` 中存在同 ID 条目：缺失 → 判 `missing-digest`"
  - No clause states whether a prior-round `fixed` row keeps `disposition: "fixed"` and whether its round-N digest entry must be copied into round N+1 `digest.json` (C-16 only defines same-round entries). Reading A (row keeps fixed, no digest copied) makes a correct round-1 fix fail round 2 with `missing-digest` exit 1; Reading B (disposition changed to reopen) silently reopens a resolved finding; the `status`/`disposition` mapping for retained `rejected` rows is likewise undefined.
- **propagation_surface**: owner page ledger schema + checker C-18/C-20 behavior + `tests/contract/test_analyze_report_persistence.py` two-round fixture (T003(b))

## a3-F003
- **severity**: MEDIUM
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:17` (C-13)
- **claim**: C-11's required retention of prior `rejected` history rows combined with C-13's mechanical formula ("Carried over = 前后两轮均出现且本轮未获有效 `fixed` 证据的 ID") classifies every retained `rejected` false-positive row as "Carried over" in the rerun delta, on the shared object "prior rejected finding in the rerun delta"; no clause excludes closed dispositions from `Carried over`.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:17` (C-13)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:15` (C-11)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
- **evidence**:
  - C-11: "误报以 `rejected` + 理由保留历史" + "上一轮 ledger 的每个 ID MUST 在第 N+1 轮 ledger 出现"
  - C-13: "**Carried over** = 前后两轮均出现且本轮未获有效 `fixed` 证据的 ID" (no exclusion for `disposition: "rejected"` or `"deferred"`).
- **propagation_surface**: report rerun-delta derivation + checker delta assertions + T003(b) guard fixture

## a3-F004
- **severity**: MEDIUM
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:12` (C-08)
- **claim**: C-08 requires CRITICAL/HIGH rows to carry validation "结论、依据与 `evidence_supported` / `evidence_not_supported`" but names no JSON field keys for the verdict ("结论") or its basis ("依据"), while C-20 requires the checker to mechanically validate "C-08 最小必填字段" — the conditional C/H validation block is not machine-checkable as specified.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:12` (C-08)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003 (e)/C/H validation fields)
- **evidence**:
  - C-08: "C/H 验证字段（经独立验证的 CRITICAL/HIGH MUST 保留 `confirm`/`downgrade`/`reject` 结论、依据与 `evidence_supported` / `evidence_not_supported` 证据边界）；字段完整形态由 owner 文档拥有"
  - C-20: "检查器 MUST 对持久化 ledger/digest 做机械校验并给出程序判决：... C-08 最小必填字段；..."
  - Only `evidence_supported` / `evidence_not_supported` are given as literal keys; "结论" and "依据" have no key names, and no contract clause states whether C-20's "最小必填字段" covers the conditional validation block.
- **propagation_surface**: owner page finding schema + checker C-20 minimal-field validation + T003 guard assertions

## a3-F005
- **severity**: MEDIUM
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:18` (C-14)
- **claim**: C-14's required `round.json` fields `scope`, `passes_run` and `sampling` have no value type/shape or vocabulary, and `sampling` is defined only as "零 finding 抽样/证据范围" although C-14 requires it in every round (including `verdict: "findings"`), so the promised "round.json schema 字段断言" is not decidable.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:18` (C-14)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:32` (trace row C-14)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003(a))
  - `.specify/specs/126-analyze-report-persistence/tasks.md:177` (T010)
- **evidence**:
  - C-14: "`scope`（轮次输入范围标识）、`passes_run`（检测 pass 清单）、`sampling`（零 finding 抽样/证据范围）、`touched_loci`（`path:line` 集合）、... `carried`（逐 carried finding 的 `{"id", "disposition", "reason"}`）"
  - C-14 trace: "| C-14 | FR-010 | round.json schema 字段断言 |"
  - No type (array/object/string), no pass-identifier vocabulary (e.g. A–I/H), no meaning of `sampling` for a non-zero-finding round, and no list-vs-set form for `touched_loci` is specified; `carried` is ambiguous between `status: "carried"` rows and C-13 "Carried over" delta rows.
- **propagation_surface**: owner page round.json schema + zero-finding verdict (C-04) + T003(a)/T010 guard assertions

## a3-F006
- **severity**: LOW
- **category**: B (ambiguity)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:11` (C-16)
- **claim**: C-16's digest schema writes `"round": <NN>` without a JSON type; `<NN>` is elsewhere the two-digit zero-padded directory token (a string, e.g. `01`), while C-14 pins round.json `round` as an integer — the digest.json `round` type is ambiguous for the checker and guard tests.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:11` (C-16)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:18` (C-14)
- **evidence**:
  - C-16: `{"schema_version": 1, "round": <NN>, "entries": {...}}`
  - C-14: "`round`（整数，与目录 `<NN>` 一致）"
- **propagation_surface**: owner page digest schema + checker `digest.json` parsing + T003(c)/T012 guard fixtures

## a3-F007
- **severity**: MEDIUM
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:16` (C-26)
- **claim**: C-26's framework-source enumeration omits `shared/definitions/framework-map.md` (and its mirror) and C-27's live-copy enumeration omits `.specify/scripts/python/analyze-report-check.py`, although C-21/C-19/T015/T022/T023 and the Expected Artifact Set rows 31/32 do require editing and mirroring them — the enumerations are incomplete relative to the same contract and task set.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:16` (C-26)
  - `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:17` (C-27)
  - `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:5` (carrier header)
  - `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:11` (C-21)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:14` (C-19)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:204` (T015), `:233` (T022), `:234` (T023)
- **evidence**:
  - C-26 lists: `skills/internal/analyze-artifacts/**`, `skills/external/sdd-loop-driver/**`, `templates/commands/analyze.md`, `shared/definitions/analyze-report-definitions.md`, `scripts/python/analyze-report-check.py`, `docs/reference/commands/analyze.md` — no `shared/definitions/framework-map.md`.
  - C-27 lists live copies: `.specify/skills/internal/analyze-artifacts/**`, `.specify/skills/sdd-loop-driver/**`, `.specify/shared/` mirrors, per-tool copies — no `.specify/scripts/python/analyze-report-check.py`.
  - C-21: registers `analyze-reports/` into `shared/definitions/framework-map.md` Feature specs row (+ mirror); T022 explicitly lists the `shared/definitions/framework-map.md` / `.specify/shared/definitions/framework-map.md` pair; T023 explicitly lists `.specify/scripts/python/analyze-report-check.py` in live copies.
- **propagation_surface**: distribution/live-copy audit (T022/T023) + DoD-5

## a3-F008
- **severity**: MEDIUM
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:14` (C-19)
- **claim**: C-19 requires `--json` to give a "结构化判定" and C-20 requires the verdict be given by exit code / structured output, but no clause pins the JSON schema (required keys, per-ID verdict map, exit/error representation), so machine consumers and guard tests cannot assert its content.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:14` (C-19)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:191` (T013)
- **evidence**:
  - C-19: "`--json` MUST 给出结构化判定"
  - C-20: "判决 MUST 由程序退出码/结构化输出给出"
  - T013: "`--json` structured verdict for machine consumption"; T003 (FR-021 probes) lists `--json` defaults only, not content assertions.
- **propagation_surface**: checker CLI JSON output + T003/T013 guard assertions + machine consumers

## a3-F009
- **severity**: MEDIUM
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:13` (C-18)
- **claim**: The checker's outcome is undefined when `digest.json` itself is missing or unparseable while the ledger declares `disposition: "fixed"`: C-18 defines a missing `entries` entry as `missing-digest` (validation failure, exit 1), while C-19 exit 2 covers missing/unparseable inputs and C-20 says unparseable/missing input returns exit 2 — no precedence is stated.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:13` (C-18)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:14` (C-19)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003(c))
- **evidence**:
  - C-18: "对声明 `disposition: "fixed"` 的每个 ledger ID，检查器 MUST 要求 `digest.json` `entries` 中存在同 ID 条目：缺失 → 判 `missing-digest`"
  - C-19: "2 = 输入/参数错误（spec 目录、`analyze-reports/` 或目标轮次缺失等）"
  - C-20: "输入不可解析/缺失错误按 C-19 退出码 2 返回"
  - T003(c): "missing digest → `missing-digest` not fixed"
- **propagation_surface**: checker exit-code contract (0/1/2) + T003(c) fixture + guard assertions

## a3-F010
- **severity**: LOW
- **category**: C (underspecification)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:11` (C-07)
- **claim**: C-07's ID grammar `^[A-Z]-\d{2}$` combined with cross-round global uniqueness and "new finding takes the next free sequence" caps each category prefix at 99 IDs for all rounds with no overflow rule; two heavy rounds (≤50 findings per round) can require `C-100`, which the regex rejects.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:11` (C-07)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
- **evidence**:
  - C-07: "ledger 中每条 finding 的 `id` MUST 匹配 `^[A-Z]-\d{2}$` ... 跨轮次全局唯一；一旦分配给某 finding MUST NOT 复用给另一 finding、MUST NOT 重编号；新 finding MUST 取该前缀下未被占用的新序号"
  - C-20: "ID 形态 `^[A-Z]-\d{2}$` 与唯一性/不复用"
- **propagation_surface**: owner page ID rule + C-07/C-20 ID validation + guard fixtures

## a3-F011
- **severity**: LOW
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/tasks.md:262` (T031)
- **claim**: T031's smoke example command begins with a leading `SPECKIT_PYTHON=/usr/bin/python3` assignment, while the same task's record format requires `smoke_command=<the command verbatim, no leading VAR=value assignment>` — obeying both makes the recorded value either non-verbatim or stripped of the env assignment C-31 mandates.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/tasks.md:262` (T031)
  - `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md:14` (C-31)
- **evidence**:
  - T031: "e.g. `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py` ... `smoke_command=<the command verbatim, no leading VAR=value assignment>`"
  - C-31: "一切测试执行 MUST 经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`；缺省并行档 `-n <effective> --dist load`）"
- **propagation_surface**: `verification.md` smoke record + GATE-4 smoke check

## a3-F012
- **severity**: LOW
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/tasks.md:280` (Phase Dependencies)
- **claim**: The Phase 10 narrative chain "T027 → T028 → T029 → T030 → T031 → T032" implies T029/T030/T031 depend on T028, but the `[blockedBy:]` tags encode no edge from T028 to any of T029 (T022,T026), T030 (T027,T029), or T031 (T027,T029,T030), so the graph permits T029–T031 before T028.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/tasks.md:280`
  - `.specify/specs/126-analyze-report-persistence/tasks.md:259` (T028)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:260` (T029)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:261` (T030)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:262` (T031)
- **evidence**:
  - Line 280: "**Polish (Phase 10)**: ... T025 可并行，T026 → T029，T027 → T028 → T029 → T030 → T031 → T032"
  - Line 260: "T029 [blockedBy: T022,T026]"; line 261: "T030 [blockedBy: T027,T029]"; line 262: "T031 [blockedBy: T027,T029,T030]"
- **propagation_surface**: tasks.md T029/T030/T031 execution ordering / review gate

## a3-F013
- **severity**: LOW
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/tasks.md:297` (Within Each Story)
- **claim**: The stated green-claim sequence ("经唯一入口运行该故事的测试函数 → 认领绿点") does not match the actual tag placement: all 33 `[green:]` tags sit on author-section/fix tasks (including T003 claiming C-28 whose verification is only `--collect-only`), while the story test-run tasks T007/T011/T014/T018 carry no green tags.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/tasks.md:297`
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003 `[green: ...#C-28]`, verify = `--collect-only`)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:161` (T005 tags C-01..C-04)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:163` (T007, no green tag)
  - `.specify/specs/126-analyze-report-persistence/tasks.md:178` (T011), `:192` (T014), `:207` (T018)
- **evidence**:
  - Line 297: "守卫模块已存在（Foundational）→ author-section ... → mirror-parity ... → 经唯一入口运行该故事的测试函数 → 认领绿点 → 下一故事"
  - T003 line 150 ends "验证：`... run-tests.sh --collect-only ...` collects successfully (rc 0)" while carrying C-28; T005 line 161 carries C-01..C-04 without running tests; T007 line 163 is the US1 verify task with no green tag.
- **propagation_surface**: tasks.md green-point accounting + story verification gates

## a3-F014
- **severity**: MEDIUM
- **category**: E (coverage gap)
- **artifact**: `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003)
- **claim**: The guard-module task T003 enumerates only positive fixtures for (a)/(b)/(d)/(e) and omits red counterexamples for normative rejection rules that C-20/C-07/C-10/C-12/C-04 require the checker to enforce: duplicate/ reused ID (`dup-id`), missing non-empty `reason`, incomplete C/H-only residue set, silent prior-ID loss, and missing carrier files not being read as zero findings.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/tasks.md:150` (T003)
  - `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md:11` (C-28)
  - `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md:15` (C-20)
  - `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md:11` (C-07), `:12` (C-08), `:14` (C-10), `:16` (C-12)
  - `.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md:14` (C-04)
- **evidence**:
  - C-28: "至少覆盖红/绿用例：(a) ... (b) ... (c) ... (d) ... (e) ..."
  - T003: "(a) report + JSONL ledger real files ... zero-finding round four files ...; (b) two-round fixture: carried finding reuses same ID / no renumber / not listed as New, new finding gets new category-prefixed ID, C/H-only residue rows equal previous-round open MEDIUM/LOW set ...; (d) coverage command arg form accepted ... stale count = 0 ...; (e) owner single definition point count = 1 ..." — no negative fixture for dup-id / missing reason / missing residue row / dropped prior ID / absent files.
  - C-07: "两个不同问题试图复用同一 ID 判校验失败（dup-id），绝不覆盖旧行"; C-12: "否则该轮 MUST NOT 被读作关闭门禁"; C-04: "缺文件（根本没有 `analyze-reports/` 或 `round-<NN>/`）MUST NOT 被读作零 finding".
- **propagation_surface**: guard module `tests/contract/test_analyze_report_persistence.py` + checker regression protection

## a3-F015
- **severity**: MEDIUM
- **category**: F (inconsistency)
- **artifact**: `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:13` (C-23)
- **claim**: Several stability/containment claims in the contract set (C-23 "页正文不被改写（只允许指针加法与守卫钉值同步）", C-27 "既有 spec 目录（125 及更早）MUST NOT 被改写", C-29 "本特性 MUST NOT 修改该 owner", C-05 "`runtime-store-layout` 不变") satisfy C-30's Closed-Set Claims rule only by cross-referencing C-33's baseline `3152eaa21` and comparison unit, but none of them names that baseline referent or comparison unit itself, so each claim is not mechanically decidable as written.
- **locations**:
  - `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md:13` (C-23), `:17` (C-27)
  - `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md:12` (C-29), `:13` (C-30), `:16` (C-33)
  - `.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md:15` (C-05)
- **evidence**:
  - C-30: "包含性/稳定性声明（如范围闭合）MUST 满足 Closed-Set Claims 五要件（基线参照物、比较单元、可派生允许差异集、补集断言 + 结构不变量、无未定义聚合词）"
  - C-23: "既有 `shared/definitions/` 与 `shared/workflow/` 页正文不被改写（只允许指针加法与守卫钉值同步）"; C-27: "既有 spec 目录（125 及更早）MUST NOT 被改写"; C-29: "本特性 MUST NOT 修改该 owner 或新增全量套件运行"
  - Only C-33 names the baseline referent and comparison unit; the four clauses above carry no pointer to C-33 or to `3152eaa21` / `git diff --name-only ... ∪ 未忽略工作树变更`.
- **propagation_surface**: scope/review verification gates (DoD-4/DoD-6, T026/T029 audits)
