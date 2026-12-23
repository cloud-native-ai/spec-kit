# analyze-a1 findings — 126-analyze-report-persistence

- line: 126-analyze-report-persistence
- run: r20261216T075255Z-126a
- package: analyze-a1 (round-1 bounded read-only analysis)
- read_domain: REQ, CHK1, CHKQ, FI, FD only (no out-of-domain file used as judgment basis)
- write_surface: .specify/specs/126-analyze-report-persistence/test-evidence/analyze/a1-findings.md (this file only)
- path_keys: REQ=.specify/specs/126-analyze-report-persistence/requirements.md; CHK1=.specify/specs/126-analyze-report-persistence/checklists/requirements.md; CHKQ=.specify/specs/126-analyze-report-persistence/checklists/requirements-quality-2026-12-16.md; FI=.specify/features.md; FD=.specify/features/126-analyze-report-persistence.md
- passes_run: A (embedded in a1-F003), B, C, E, F, G (0 findings; evidence in linkage summary), H (accountability below); D not adjudicable in-domain (constitution.md cross-domain); I not adjudicable in-domain (judged object plan.md cross-domain)
- readings: REQ 400 lines / 23 FR / 10 SC / 7 US / 14 Edge Cases / 15 A / 8 RS / 6 EP / 14 Q / 23 可复算判据; CHK1 17 items all [x], 0 unchecked, 0 [Gap]; CHKQ 40 items all unchecked, 4 [Gap]; FI:7 Total Features 121; FI:137 row 126 Planned; FD:6 Status Planned
- findings_total: 39 (CRITICAL 0 / HIGH 5 / MEDIUM 27 / LOW 7)

## Findings

- id: a1-F001 | severity: HIGH | category: B | artifact: REQ:232 (FR-001)
  - claim: FR-001's "逐字承载" has no defined comparison-payload window (quotes, `User description:` prefix, blockquote `>` prefixes) and no durable baseline copy/fingerprint, so SC-010's verbatim-equality acceptance is not re-computable once the transient brief is cleaned.
  - locations: REQ:232 (FR-001); REQ:365 (SC-010); CHKQ:17-18 (CHK001-CHK002)
  - evidence: FR-001 "`**Input**` 字段 MUST 逐字承载派发简报 §1 的用户授权原文（两段原样，不增删改、不翻译、不概括）"; SC-010 "`**Input**` 与简报 §1 逐字符一致、§2 特性切片逐字一致（`test-evidence/verbatim-check.txt`）"; CHK001 "该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/126-analyze-report-persistence/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹".
  - propagation_surface: SC-010 acceptance criterion / FR-001 verification

- id: a1-F002 | severity: HIGH | category: F | artifact: REQ:238 (FR-004)
  - claim: The approved write-surface closed enumeration excludes `round.json` ("report/ledger/digest" only) while FR-002/FR-005/FR-010/Edge Cases require writing `round.json`; SC-004's "新增/更新仅限声明的 report/ledger/digest 路径" makes the clauses mutually exclusive on the shared object `round.json`.
  - locations: REQ:238 (FR-004); REQ:359 (SC-004); REQ:220 (Edge Cases); REQ:236 (FR-002); REQ:239 (FR-005); REQ:247 (FR-010); REQ:219 (round record)
  - evidence: FR-004 "获准写面仅限：本特性声明的 report/ledger/digest 文件（位于 `<spec-dir>` 内）与既有 Wrap-up 记账" vs same clause "clarify 裁定持久化落盘（report/ledger/digest/round record）"; FR-002 "四件固定拼写文件：`report.md`、`findings.jsonl`、`digest.json`、`round.json`"; SC-004 "新增/更新仅限声明的 report/ledger/digest 路径"; Edge Cases:220 "除声明的 report/ledger/digest 与 Wrap-up 记账外，analyze 不写任何文件".
  - propagation_surface: SC-004 acceptance criterion + FR-002/FR-010 persistence write contract

- id: a1-F003 | severity: HIGH | category: F | artifact: REQ:257 (FR-014)
  - claim: "全仓定义点计数 MUST = 1" (FR-014/SC-005) is self-referential and lacks a mechanical counting criterion: REQ itself restates the full contract body (paths, ID regex, disposition vocabulary, 11 round.json fields, digest.json schema), while FR-014 enumerates only six consumer surfaces and neither excludes the spec chain (REQ/contracts/data-model) nor defines what counts as a definition point.
  - locations: REQ:257 (FR-014); REQ:360 (SC-005); REQ:236 (FR-002); REQ:243 (FR-006); REQ:245 (FR-008); REQ:247 (FR-010); REQ:252 (FR-012); CHKQ:22 (CHK003); CHKQ:56 (CHK022)
  - evidence: FR-014 "report/ledger/digest 的完整规范正文（路径约定与文件拼写、ledger 字段与最小记录 schema、stable ID 规则、disposition 封闭词表与残留规则、跨轮次规则与 round record 字段、after-text digest 契约与核对规则、只读例外）MUST 拥有恰一个权威 owner 文档 ... 全仓定义点计数 MUST = 1"; SC-005 "判据：定义点检索计数 + 指针解析"; REQ:247 enumerates "`round.json` 必填字段：`schema_version`（1）..."; CHK022 "spec 自身的 `contracts/` 与 `data-model.md` 也完整枚举字段与封闭词表，它们是否被明文排除在计数之外".
  - propagation_surface: SC-005 acceptance criterion + FR-020(e) guard + owner-document/contracts authoring

- id: a1-F004 | severity: HIGH | category: F | artifact: REQ:138 (US3 Acceptance Scenario 1)
  - claim: US3 scenario 1 allows a location to address "一行/区间", conflicting with FR-011/FR-012/FR-013's single-line grammar `<repo-relative-path>:<line>` (split at last colon, 1-based line, checker reads "当前文件该行"); error attribution for colon-containing paths or non-positive line numbers (stale vs invalid) is also unstated.
  - locations: REQ:138; REQ:251 (FR-011); REQ:253 (FR-013); CHKQ:37 (CHK012)
  - evidence: US3-1 "每个位置形如 `path:line` 且可定位到被分析产物中的一行/区间（承载：FR-011）"; FR-011 "MUST 以 `<repo-relative-path>:<line>` 记录（... 1 起始行号；路径不含换行，按最后一个冒号切分），指向被分析产物文本中可核对的一行"; FR-013 "读取当前文件该行（去行终止符）".
  - propagation_surface: SC-003 acceptance criterion + analyze-report-check.py (FR-021)

- id: a1-F005 | severity: HIGH | category: C | artifact: REQ:364 (SC-009)
  - claim: SC-009's containment claim lacks the comparison unit and a mechanically derivable allowed-delta set (allowed set is prose categories; structural invariant is only "未定义聚合词清零"); per CHK037 the five Closed-Set Claims elements exist only in contract C-33, so SC-009 is not mechanically decidable from requirements.
  - locations: REQ:364 (SC-009); REQ:275 (FR-023); REQ:365 (SC-010); CHKQ:89 (CHK037); CHK1:18
  - evidence: SC-009 "相对 feature base 提交 `3152eaa21` 的变更集闭合于本特性允许差异集（126 spec 产物/证据类、features.md 126 行与详情、...）... 未定义聚合词清零（判据：变更集清单与允许集之差为空 + 结构不变量）" (no derivation command/scope or enumerated set); CHK037 "比较单元未在 SC 行内点名、可派生允许差异集是等于 plan EAS 具名成员加 126 spec 证据路径族还是散文类别、结构不变量具体指哪些，是否只在契约 C-33 中完整成立？".
  - propagation_surface: SC-009 acceptance criterion (containment claim)

- id: a1-F006 | severity: MEDIUM | category: C | artifact: REQ:247 (FR-010)
  - claim: `sampling` is an unconditional required field semantically scoped to "零 finding 抽样/证据范围" with no value/shape defined for `verdict: "findings"` rounds; whether `verdict: "zero-findings"` iff 0-line ledger and `findings` iff non-empty ledger are biconditional (conflict -> validation failure?) is unstated; round.json `scope`/`passes_run`/`sampling` value types and `carried[].reason` (shaped for every carried finding) vs FR-007's conditional reason rule are also unpinned.
  - locations: REQ:239 (FR-005); REQ:244 (FR-007); REQ:247 (FR-010); REQ:296 (Key Entities); CHKQ:24 (CHK005, [Gap])
  - evidence: FR-010 lists "`sampling`（零 finding 抽样/证据范围）" among unconditional 必填字段 and "`carried`（逐 carried finding 的 `{\"id\", \"disposition\", \"reason\"}`）"; FR-007 "条件字段 `reason`（`deferred`/`rejected` 与全部 residue row 必填非空）"; FR-005 "`round.json` 的 `verdict: \"zero-findings\"`、`passes_run` 与 `sampling`"; CHK005 asks both questions.
  - propagation_surface: owner schema + analyze-report-check.py validation + round.json fixtures

- id: a1-F007 | severity: MEDIUM | category: C | artifact: REQ:243 (FR-006)
  - claim: FR-006 fixes ID shape `^[A-Z]-\d{2}$` with "类别首字母" prefix but neither closes the `category` value domain nor defines the category-to-prefix mapping (non-uppercase initial; categories sharing one initial); 2-digit sequence overflow (>99 per prefix) behavior is undefined.
  - locations: REQ:243 (FR-006); REQ:244 (FR-007); REQ:292 (Key Entities); CHKQ:29 (CHK007, [Gap])
  - evidence: FR-006 "形态为 `^[A-Z]-\d{2}$`——以类别首字母（单个大写字母）为前缀、两位零填充序号 ... 新 finding 取该前缀下未被占用的新序号"; FR-007 requires `category` with no closed set; CHK007 "`category` 的取值域未列封闭集或映射规则（`category` 首字母非大写如何处置、`Code` 与 `Consistency` 同首字母是否共享一个 `[A-Z]` 序号空间）；每前缀两位序号上限 99 溢出后的行为是否说明？".
  - propagation_surface: ledger schema + analyze-report-check.py ID validation + fixtures

- id: a1-F008 | severity: MEDIUM | category: C | artifact: REQ:266 (FR-017)
  - claim: Driver analyze artifact verification is required to point at newest `round-NN` `report.md`/`findings.jsonl`, but behavior when `analyze-reports/` or any `round-NN` is absent (analyze not run vs zero persistence) — fail stage as missing artifact or skip/degrade — has no explicit criterion.
  - locations: REQ:266 (FR-017); REQ:362 (SC-007); REQ:218 (Edge Case); CHKQ:68 (CHK028, [Gap])
  - evidence: FR-017 "MUST 改为指向 `<spec-dir>/analyze-reports/round-<NN>/` 最新轮次（现存 `round-NN` 最大编号）的持久化 `report.md` 与 `findings.jsonl`"; REQ:218 only "缺文件（根本没有 `analyze-reports/` 目录）不得被当作零 finding"; CHK028 "driver 判 stage 失败（缺产物）还是跳过/降级，是否有显式判据？".
  - propagation_surface: driver U4 artifact verification + SC-007

- id: a1-F009 | severity: MEDIUM | category: E | artifact: REQ:257-258 (FR-014/FR-015)
  - claim: Requirements never mentions the directory-governance §3 duty to register `<spec-dir>/analyze-reports/` same-pass in `shared/definitions/framework-map.md` Feature specs row (+mirror); per CHK030 the duty exists only in contract C-21/plan/tasks, and whether FR-015's "existing owner page body unchanged (only pointer addition)" covers such a row annotation is unclear.
  - locations: REQ:257-258 (FR-014/FR-015); REQ:267 (FR-018); CHKQ:70 (CHK030, [Gap])
  - evidence: `grep -n 'framework-map' REQ` = 0 hits; CHK030 "`<spec-dir>/analyze-reports/` 按 `shared/guidelines/directory-governance.md` §3 须同趟登记 `shared/definitions/framework-map.md` 的 Feature specs 行（+镜像），该义务只出现在契约 C-21 与 plan/tasks，requirements 的 FR-014/FR-015 及全文未提及 framework-map 或目录登记".
  - propagation_surface: none (plan/tasks/contracts already carry the duty per CHK030; requirements-text omission only)

- id: a1-F010 | severity: MEDIUM | category: C | artifact: REQ:211-212 (Edge Cases)
  - claim: Incomplete/malformed carriers are only partly specified: one missing file of four, corrupted round.json, and non-conforming entries under `analyze-reports/` (`round-1`, `round-001`, temp dirs) — how round number is computed, how errors report/preserve, and how consumers distinguish "not run" from "corrupted" are undefined.
  - locations: REQ:211-212 (Edge Cases); REQ:236 (FR-002); REQ:247 (FR-010); REQ:273 (FR-021); CHKQ:25 (CHK006)
  - evidence: Edge Cases:211 "有 ledger 但格式损坏时显式报错并保留原文件，不静默覆盖"; :212 "新轮次号 = `<spec-dir>/analyze-reports/` 下现存最大 `round-NN` + 1 ... 目标路径已存在或格式损坏时显式报错并保留原文件"; FR-021 only "2 = 输入/参数错误（spec 目录、`analyze-reports/` 或目标轮次缺失等）"; CHK006 asks the non-`round-NN` entry and consumer-distinction questions.
  - propagation_surface: FR-021 checker round lookup + FR-017 driver verification + owner doc

- id: a1-F011 | severity: MEDIUM | category: E | artifact: REQ:272-273 (FR-020/FR-021)
  - claim: FR-021's checker validation enumeration ("对持久化 ledger/digest 做机械校验：...") omits `round.json` required fields (FR-010's 11 fields) and FR-007's conditional C/H validation fields (`confirm`/`downgrade`/`reject` conclusion + `evidence_supported`/`evidence_not_supported` boundaries), while FR-020(a) guards only "报告与 JSONL ledger ... 最小必填字段"; no deterministic validation duty is assigned to those fields (key names for 结论/依据 also unpinned).
  - locations: REQ:244 (FR-007); REQ:247 (FR-010); REQ:272-273 (FR-020/FR-021); REQ:356 (SC-001)
  - evidence: FR-021 "对持久化 ledger/digest 做机械校验：JSONL 可解析、最小必填字段、ID 形态 `^[A-Z]-\d{2}$` 与唯一性/不复用、disposition 封闭集与必需理由、C/H-only residue 行集合完整、上一轮 ID 无静默丢失、`fixed` 的 digest 存在性与 FR-013 的 match/stale 判定"; FR-007 "条件字段 `reason` ... 与 C/H 验证字段（经独立验证的 CRITICAL/HIGH MUST 保留 `confirm`/`downgrade`/`reject` 结论、依据与 `evidence_supported` / `evidence_not_supported` 证据边界）".
  - propagation_surface: FR-021 checker contract + FR-020 guards

- id: a1-F012 | severity: MEDIUM | category: B | artifact: REQ:246 (FR-009)
  - claim: "同一 finding 跨轮沿用 ID" has no decidable identity rule (same locus, same claim, or semantic judgment) while the rerun delta must be "由前后持久化记录确定性派生"; and "跨轮次历史全局唯一" scope is undefined (per spec-dir vs repo-wide; separate specs each `H-01`?).
  - locations: REQ:243 (FR-006); REQ:246 (FR-009); REQ:214 (Edge Case dup-id); CHKQ:30 (CHK008)
  - evidence: FR-009 "对同一 finding MUST 沿用上一轮 ID ... Resolved / New / Carried over 的 rerun delta MUST 能由前后持久化记录确定性派生"; FR-006 "跨轮次历史全局唯一"; CHK008 asks "依据何种可判定规则认定某 finding 与上一轮某 ID 是'同一 finding' ... 以及'跨轮次历史全局唯一'是同一 spec-dir、同一仓库还是全仓".
  - propagation_surface: FR-021 cross-round validation + owner doc + round-2 fixtures

- id: a1-F013 | severity: MEDIUM | category: C | artifact: REQ:244-245 (FR-007/FR-008)
  - claim: No legal-combination constraint is defined for `status` (`new`/`carried`/`residue`) x `disposition` (`open`/`fixed`/`deferred`/`rejected`): FR-008 permits any closed-set disposition on a residue row (e.g., `residue`+`fixed` conflicts with residue semantics and `fixed` digest match), and whether `new`+`fixed` or the status of a previously-seen finding fixed this round is legal/invalid is unstated.
  - locations: REQ:244 (FR-007); REQ:245 (FR-008); CHKQ:31 (CHK009)
  - evidence: FR-007 "`status`（`new`/`carried`/`residue` 封闭集，表示本轮来源）"; FR-008 residue row "（同 ID、`status: \"residue\"`、封闭词表内 `disposition` 与非空 `reason`）"; CHK009 "是否禁止 `status: \"residue\"` 搭配 `disposition: \"fixed\"` 或 `status: \"new\"` 搭配 `fixed`，residue row 的 disposition 必须取何值，非法组合是否判校验失败？".
  - propagation_surface: analyze-report-check.py validation + ledger fixtures

- id: a1-F014 | severity: MEDIUM | category: B | artifact: REQ:245 (FR-008)
  - claim: "C/H-only 的 round 2" lacks a trigger definition (`mode: "c-h-only"` appears only in FR-010), whether round 1 can be c-h-only is unstated, and "MUST NOT 被读作关闭门禁" names no consumer/judgment subject or output that refuses the gate when residue rows are missing.
  - locations: REQ:245 (FR-008); REQ:247 (FR-010); REQ:357 (SC-002); CHKQ:32 (CHK010)
  - evidence: FR-008 "C/H-only 的 round 2 MUST 把上一轮所有 open 的 MEDIUM/LOW finding 作为 residue row 列入 ledger ... 否则该轮 MUST NOT 被读作关闭门禁"; FR-010 "`mode`（`full` | `c-h-only`）"; CHK010 "触发条件（只复检 CRITICAL/HIGH 跳过 MEDIUM/LOW）与 round 1 是否可为 `c-h-only` 是否写明；residue 集合缺项时 ... 指哪个消费者/判据 ... 以什么输出拒绝？".
  - propagation_surface: driver analyze gate + checker output + round.json mode semantics

- id: a1-F015 | severity: MEDIUM | category: F | artifact: REQ:356 (SC-001)
  - claim: SC-001's minimal-required-field list enumerates only 7 fields (id/category/severity/claim/locations/evidence/disposition) and omits `status` and `round` that FR-007 and Key Entities require in every finding row — two clauses specify different minimal field sets for the same ledger row.
  - locations: REQ:244 (FR-007); REQ:291 (Key Entities); REQ:356 (SC-001)
  - evidence: FR-007 "MUST 至少记录 `id`、`category`、`severity` ... `disposition`（FR-008）、`status`（`new`/`carried`/`residue` 封闭集，表示本轮来源）与 `round`（整数轮次号）"; SC-001 "含最小必填字段（id/category/severity/claim/locations/evidence/disposition）".
  - propagation_surface: SC-001 acceptance criterion + guard field assertions

- id: a1-F016 | severity: MEDIUM | category: B | artifact: REQ:237 (FR-003)
  - claim: "报告主表与 ledger 记录集合 MUST 一致" (FR-003/SC-001) does not define the comparison unit — ID-set equality vs per-field record equality; records with equal IDs but differing fields may or may not satisfy it.
  - locations: REQ:237 (FR-003); REQ:356 (SC-001); CHKQ:23 (CHK004)
  - evidence: FR-003 "报告主表与 ledger 记录集合 MUST 一致"; FR-003 判据 "集合与报告主表一致（SC-001）"; SC-001 "且记录集合与报告主表一致"; CHK004 "一致是指 ID 集合相等还是逐字段相等，仅 ID 相等而字段有出入是否合法？".
  - propagation_surface: SC-001 acceptance criterion + report/ledger fixtures

- id: a1-F017 | severity: MEDIUM | category: C | artifact: REQ:253 (FR-013)
  - claim: FR-013 enumerates only `missing-digest`/`stale`/`match`, while FR-021's CLI verdict enum adds `invalid` without any trigger condition in requirements (per CHK013 it exists only in contract C-18); the fourth verdict's boundary is undecidable from requirements.
  - locations: REQ:253 (FR-013); REQ:273 (FR-021); REQ:358 (SC-003); CHKQ:38 (CHK013)
  - evidence: FR-013 lists only "缺失 → 判 `missing-digest`", "判 `match`（通过）", "一律判 `stale`"; FR-021 "digest 逐条 verdict `match`/`stale`/`missing-digest`/`invalid`"; CHK013 "其触发条件 ... 只在契约 C-18 中定义；脱离契约时需求是否能判定该 verdict 的边界？".
  - propagation_surface: checker verdict schema + SC-003 acceptance criterion

- id: a1-F018 | severity: MEDIUM | category: C | artifact: REQ:252-253 (FR-012/FR-013)
  - claim: Cross-consistency between digest `entries` and ledger is undefined: orphan entries (ID absent from ledger), digest entries supplied for non-fixed findings (and what `after_text` means for an unfixed finding), and whether a `fixed` digest must be same-round `round-<NN>`/same-ID (cross-round borrowing/merging) are unstated.
  - locations: REQ:252-253 (FR-012/FR-013); REQ:295 (Key Entities); CHKQ:39 (CHK014)
  - evidence: FR-012 "系统 MUST 持久化一份按 stable finding ID 键入的 digest 文件 ... 每条 digest 项 MUST 记录该 finding 的 ... `after_text`（locus 处修复后该行去除行终止符后的原文 ...）"; FR-013 only constrains "`disposition: \"fixed\"` 的每个 ID MUST 在 digest `entries` 中有同 ID 条目"; CHK014 asks 孤儿条目/非 fixed 条目/跨轮借用.
  - propagation_surface: checker validation + owner doc + digest fixtures

- id: a1-F019 | severity: MEDIUM | category: C | artifact: REQ:273 (FR-021)
  - claim: `--round <NN>` grammar/default boundary is unsealed: whether `<NN>` must be two-digit zero-padded (reject `1` vs normalize), behavior when `analyze-reports/` is empty/absent, whether round 1 skips "上一轮 ID 无静默丢失"/residue-completeness checks, and whether `mode` is read solely from round.json are unstated.
  - locations: REQ:273 (FR-021); REQ:245 (FR-008); CHKQ:44 (CHK016)
  - evidence: FR-021 "`--spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`；默认 `--round` = `<spec-dir>/analyze-reports/` 下最大 `round-NN`；... 2 = 输入/参数错误（spec 目录、`analyze-reports/` 或目标轮次缺失等）"; CHK016 asks these edges.
  - propagation_surface: analyze-report-check.py CLI + guard fixtures

- id: a1-F020 | severity: MEDIUM | category: C | artifact: REQ:273 (FR-021)
  - claim: `--repo` default resolution failure is undefined: when no ancestor containing `.specify/` exists and `--repo` is omitted, whether exit 2 or cwd fallback; resolution behavior under worktrees/symlinks (path-resolution pitfall) is not stated.
  - locations: REQ:273 (FR-021); CHKQ:45 (CHK017)
  - evidence: FR-021 "`--repo` 缺省取 `<spec-dir>` 最近的含 `.specify/` 祖先（locus 按仓库根相对路径解析）"; CHK017 "不存在这样的祖先且未传 `--repo` 时是 exit 2 还是回退 cwd，工作树/符号链接路径下如何解析（已知'路径解析陷阱'是否被考虑）？".
  - propagation_surface: analyze-report-check.py repo-root resolution + guards

- id: a1-F021 | severity: MEDIUM | category: B | artifact: REQ:273 (FR-021)
  - claim: `--json` structured output schema and verdict-to-exit-code mapping are not defined in requirements: top-level keys/per-item structure (only summarized in C-19 per CHK018), whether missing-digest/stale/invalid all map to exit 1, whether empty ledger/zero fixed exits 0, and whether non-digest validation failures (e.g., residue gap) use exit 1 are unstated.
  - locations: REQ:273 (FR-021); REQ:358 (SC-003); CHKQ:46 (CHK018)
  - evidence: SC-003 "判决由程序退出码/结构化输出给出"; FR-021 "退出码 0 = 全部通过、1 = 校验失败（输出失败项与 digest 逐条 verdict ...）、2 = 输入/参数错误"; "`--json` 给出结构化判定，供 analyze 门与消费方复算（MUST NOT 依赖模型判读）"; CHK018.
  - propagation_surface: analyze gate/consumers parsing --json + SC-003 acceptance criterion

- id: a1-F022 | severity: MEDIUM | category: B | artifact: REQ:262 (FR-016)
  - claim: FR-016's guard requirement "校核记录的命令参数形态可被引擎解析（非 exit 2 参数错误）" is ambiguous: actual invocation of account-clause-coverage.py (read-only) vs static parse of its argparse declaration, and whether "parse" requires merely non-exit-2 or a valid execution result.
  - locations: REQ:262 (FR-016); REQ:361 (SC-006); CHKQ:63 (CHK026)
  - evidence: FR-016 "确定性守卫 MUST 校核记录的命令参数形态可被引擎解析（非 exit 2 参数错误）"; CHK026 "是在守卫中实际调用 `account-clause-coverage.py`（只读）还是静态解析其 argparse 声明，'解析'是否仅要求非 exit 2 即可还是要求执行结果合法？".
  - propagation_surface: FR-020(d) guard + SC-006 acceptance criterion

- id: a1-F023 | severity: MEDIUM | category: C | artifact: REQ:272 (FR-020)
  - claim: "既有守卫断言 MUST NOT 被削弱" (FR-016/FR-020/SC-008) lacks an operational criterion (assertion count / test-name set / failure-name baseline `comm -13` / file bytes) and a named protected guard set; who freezes the baseline and when is also unstated.
  - locations: REQ:69 (既有约束); REQ:262 (FR-016); REQ:272 (FR-020); REQ:363 (SC-008); CHKQ:64 (CHK027); CHKQ:75 (CHK032)
  - evidence: FR-016 "该既有断言 MUST NOT 被削弱或改写"; FR-020 "既有守卫断言 MUST NOT 被削弱"; SC-008 "既有守卫断言未被削弱"; CHK032 "未点名受保护守卫集合（plan/tasks 列 8 个相关测试文件），也未说明以断言数、测试名集合还是失败名基线 `comm -13` 比较来判定，冻结基线由谁何时产出？".
  - propagation_surface: FR-020 guard implementation + SC-008 acceptance criterion

- id: a1-F024 | severity: MEDIUM | category: C | artifact: REQ:272 (FR-020)
  - claim: FR-020's (a)-(e) mandatory red/green guard coverage omits per-cluster expected "red/green" verdict definitions and negative cases (dup-id reuse, missing residue row, stale/sha256 contradiction, orphan digest entry, residual stale `--spec`), and does not name determinism/offline criteria (no randomness/time dependence, fixture isolation, static vs runtime offline).
  - locations: REQ:272 (FR-020); REQ:363 (SC-008); CHKQ:74 (CHK031)
  - evidence: FR-020 lists (a)-(e) as "至少覆盖红/绿用例" without per-cluster expected verdicts; CHK031 "每簇'红'是否定义为缺主体时失败、补齐后转绿，负例 ... 是否在需求层给出预期判决；确定性/无网络的判据 ... 是否点名？".
  - propagation_surface: FR-020 guard tests + SC-008 acceptance criterion

- id: a1-F025 | severity: MEDIUM | category: E | artifact: REQ:359 (SC-004)
  - claim: FR-020's mandatory guard list (a)-(e) includes no read-only-boundary case (analysis-object artifacts byte-unchanged / approved write-surface only), although SC-004's evidence pointer says "守卫输出与运行前后 diff 读数"; no deterministic guard is required for the read-only boundary.
  - locations: REQ:238 (FR-004); REQ:272 (FR-020); REQ:359 (SC-004); REQ:363 (SC-008)
  - evidence: SC-004 "判据：字节比对 + 路径清单 + 结构化搜索；证据指针：守卫输出与运行前后 diff 读数"; FR-020 enumerates "(a) 报告与 JSONL ledger ... (b) 两轮 fixture ... (c) digest ... (d) coverage 命令参数形态 ... (e) owner 单一定义点 ..." — no read-only/byte-unchanged item.
  - propagation_surface: SC-004/SC-008 acceptance criterion + FR-020 guard suite

- id: a1-F026 | severity: MEDIUM | category: C | artifact: REQ:258 (FR-015)
  - claim: FR-015 requires "最小指针加法" alignment of conflicting read-only sentences but does not list the existing pinned literals to preserve (per CHK024: `strictly read-only on artifacts`, `wrap-up engine entries`, `read-only **on artifacts**`, `no artifact writes`, `sanctioned bookkeeping exception`), nor whether original sentences may be rewritten or only appended; the "不破坏既有钉值" anchor is not in requirements.
  - locations: REQ:258 (FR-015); REQ:360 (SC-005); CHKQ:58 (CHK024)
  - evidence: FR-015 "与持久化直接冲突的只读表述（... SKILL.md 的 sanctioned exception 句与 ... validation-and-report.md §6 的 “No file writes.” 句）以最小指针加法对齐到 owner 文档的只读例外 ... 不改写检测/severity/验证波方法正文"; CHK024 lists pinned literals and asks "允许原句改写还是只许追加指针，'不破坏既有钉值'的判定锚在需求内是否可查？".
  - propagation_surface: owner page edits (SKILL.md / validation-and-report.md) + existing guard tests

- id: a1-F027 | severity: MEDIUM | category: B | artifact: REQ:257 (FR-014)
  - claim: FR-014's consumer-surface list may not be exhaustive (framework-map, README, other driver references are not named) and "摘要 + 指针" vs "复述规则表/词表/字段枚举" has no mechanical criterion for SC-005's "指针解析".
  - locations: REQ:257 (FR-014); REQ:360 (SC-005); CHKQ:57 (CHK023)
  - evidence: FR-014 "其他面（`skills/internal/analyze-artifacts/SKILL.md`、其 `references/`、`templates/commands/analyze.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`references/dispatch-recipes.md`、`docs/reference/commands/analyze.md`）MUST 以路径/锚点引用该 owner"; CHK023 "六个消费面是否穷举 ... 何种措辞算'摘要 + 指针'、何种算'复述规则表'，需求文本是否给出可机械检查的判据？".
  - propagation_surface: SC-005 acceptance criterion + owner-doc consumer wiring

- id: a1-F028 | severity: MEDIUM | category: F | artifact: REQ:399 (Clarifications Q&A)
  - claim: Stale-form clearing scope count conflicts across artifacts: REQ Clarifications says "6 个 analyze 面（源技能/镜像/命令模板/3 份 per-tool 副本）" and REQ 现状锚点 records 3 per-tool copies, while FD (plan 阶段补充) records "7 个 analyze 面 ... 含 `.github/prompts/speckit.analyze.prompt.md` 第 4 份 per-tool 副本" and CHKQ:62 records plan/research measured 7 files / 4 copies.
  - locations: REQ:399; REQ:75 (现状锚点); FD:39; FD:71; CHKQ:62 (CHK025)
  - evidence: REQ:399 "陈旧 `--spec <spec-dir>` 在 6 个 analyze 面（源技能/镜像/命令模板/3 份 per-tool 副本）计数清零"; FD:71 "7 个 analyze 面陈旧 `--spec <spec-dir>` 形态清零为 `--spec-dir <spec-dir>`（含 `.github/prompts/speckit.analyze.prompt.md` 第 4 份 per-tool 副本，C-D1）"; REQ:75 "per-tool analyze 命令副本 3 份在位（`.claude/commands/speckit.analyze.md`、`.qoder/commands/speckit.analyze.md`、`.opencode/command/speckit.analyze.md`）".
  - propagation_surface: FR-016/SC-006 clearing scope + implement file list

- id: a1-F029 | severity: MEDIUM | category: E | artifact: REQ:267 (FR-018)
  - claim: FR-018 enumerates `specify init` copy paths as "(templates / skills / shared)" and RS-005 repeats that, but the new checker lives under `scripts/python/` (`analyze-report-check.py`, mirror `.specify/scripts/python/...`); the enumerated copy surface and fresh-init acceptance ("技能、模板与 owner 文档") do not cover the checker (contract C-26 / research M-04 include scripts per CHK035).
  - locations: REQ:267 (FR-018); REQ:273 (FR-021); REQ:328 (RS-005); CHKQ:84 (CHK035)
  - evidence: FR-018 "`specify init` 既有复制路径（templates / skills / shared）负责把改动带给下游项目"; RS-005 "`specify init` 分发（templates / skills / shared 复制到下游项目）" + Joint acceptance "fresh init fixture/断言收到更新后的技能、模板与 owner 文档（SC-007）"; FR-021 checker "`scripts/python/analyze-report-check.py`（...镜像 `.specify/scripts/python/analyze-report-check.py` ...）"; CHK035 "需求是否漏列 scripts 复制面".
  - propagation_surface: FR-018/SC-007 distribution + fresh-init assertions

- id: a1-F030 | severity: MEDIUM | category: B | artifact: REQ:266 (FR-017)
  - claim: Driver wording acceptance boundaries are not mechanically decidable: "阶段日志可保留为补充而不再是唯一产物" / SC-007 "非 log-only" lack a banned-phrase/negative-assertion list (e.g., existing phrases from REQ:74 `findings 报告正文`, `只读命令，不产新提交`), and FR-017's "驱动文案 MUST NOT 复述 ledger schema 或字段枚举" has no mechanical check.
  - locations: REQ:266 (FR-017); REQ:74 (现状锚点); REQ:362 (SC-007); CHKQ:69 (CHK029)
  - evidence: FR-017 "阶段日志可保留为补充而不再是唯一产物 ... 驱动文案 MUST NOT 复述 ledger schema 或字段枚举"; REQ:74 quotes existing "findings 报告正文输出于本次阶段日志——只读命令不产新提交"; CHK029 asks for 禁用短语/否定断言清单 and mechanical check.
  - propagation_surface: FR-017/SC-007 acceptance criterion + guard

- id: a1-F031 | severity: MEDIUM | category: C | artifact: REQ:267-268 (FR-018/FR-019)
  - claim: "无新增漂移" baseline and alignment predicates are undefined: the baseline for generator `--check` comparison is unstated (pre-edit output?), and "表述与 owner 对齐"/"既有 spec 目录不被改写" lack decidable predicates (banned old phrase + owner pointer / git diff path check) in requirements.
  - locations: REQ:267-268 (FR-018/FR-019); REQ:362 (SC-007); CHKQ:85 (CHK036)
  - evidence: FR-018 "生成器检查无新增漂移 + fresh init 产物断言（SC-007）"; FR-019 "镜像 parity 检查 rc 0 且文档表述与 owner 一致"; CHK036 "SC-007 的'无新增漂移'以什么基线（编辑前 `--check` 输出）比较、'表述与 owner 对齐'与'既有 spec 目录不被改写'是否有可判定谓词（禁用旧短语 + 含 owner 指针 / git diff 路径检查）？".
  - propagation_surface: SC-007 acceptance criterion + guard tests

- id: a1-F032 | severity: MEDIUM | category: B | artifact: REQ:274 (FR-022)
  - claim: Segmented-run boundary checkability is ambiguous: whether "不修改该 owner 或新增全量套件运行" (FR-022/SC-009) is judged by changeset path check or run-record check, and whether this feature's own implement/review two-slot full runs are excluded from "新增全量套件运行", is unstated.
  - locations: REQ:274 (FR-022); REQ:364 (SC-009); CHKQ:79 (CHK033)
  - evidence: FR-022 "本特性 MUST NOT 修改该 owner 或新增全量套件运行"; SC-009 "判据：变更集清单与允许集之差为空 + 结构不变量"; CHK033 "该义务靠变更集路径检查还是运行记录检查；本特性自身 implement/review 阶段按两槽位预算进行的全量运行是否不在此禁令内，边界措辞是否给出区分？".
  - propagation_surface: SC-009 acceptance criterion + review/implement test-execution criteria

- id: a1-F033 | severity: LOW | category: C | artifact: REQ:238 (FR-004)
  - claim: Read-only proof carrier/re-run obligation is undefined: FR-004/A-07 require the validation-wave `git status --porcelain` proof before persistence writes, but do not say whether proof output/snapshot must be persisted (where, format) or whether proof must be re-run after writes (process-order only).
  - locations: REQ:238 (FR-004); REQ:308 (A-07); REQ:219 (Edge Cases); REQ:359 (SC-004); CHKQ:51 (CHK020)
  - evidence: FR-004 "既有 validation wave 的只读证明（`git status --porcelain` 未变化）MUST 与获准写面相容：... 落盘 ... 发生在 validation wave 完成且只读证明通过之后"; CHK020 "是否要求把证明输出/快照落盘为证据（落在哪、何格式）、落盘后是否必须复跑证明，还是仅作流程时序要求？".
  - propagation_surface: SC-004 evidence + owner-doc read-only procedure

- id: a1-F034 | severity: LOW | category: B | artifact: REQ:252-253 (FR-012/FR-013)
  - claim: `after_text` / `sha256` comparison semantics leave `\n` vs `\r\n` line-terminator stripping, non-UTF-8 line handling, and explicit recomputation wording (`sha256(after_text)` vs stored `sha256`) under-specified for byte-exact checking.
  - locations: REQ:252 (FR-012); REQ:253 (FR-013); REQ:295 (Key Entities); CHKQ:40 (CHK015)
  - evidence: FR-012 "`after_text`（locus 处修复后该行去除行终止符后的原文，保留首尾空白）与 `sha256`（`after_text` UTF-8 字节的小写 hex SHA-256）"; FR-013 "当前行文本与 `after_text` 逐字相等且 `sha256` 等于 `sha256(after_text)`"; CHK015 asks `\n`/`\r\n` stripping and non-UTF-8 rules.
  - propagation_surface: analyze-report-check.py match/stale determination

- id: a1-F035 | severity: LOW | category: B | artifact: REQ:252 (FR-012)
  - claim: digest.json `round` value type is ambiguous: the structure literal uses `"round": <NN>` while `<NN>` is defined as a two-digit zero-padded round number (e.g. `01`, invalid JSON number) and round.json defines `round` as integer; int vs zero-padded string is unstated.
  - locations: REQ:247 (FR-010 "`round`（整数，与目录 `<NN>` 一致）"); REQ:252 (FR-012); REQ:304 (A-03 两位零填充轮次号); REQ:295 (Key Entities)
  - evidence: FR-012 `{"schema_version": 1, "round": <NN>, "entries": {"<ID>": {...}}}`; FR-010 "`round`（整数，与目录 `<NN>` 一致）"; A-03 "两位零填充轮次号，从 `01` 起".
  - propagation_surface: digest.json schema + checker fixtures

- id: a1-F036 | severity: LOW | category: B | artifact: REQ:274 (FR-022)
  - claim: FR-022's parenthetical restates the test-budget owner's rule text (baseline = implement 起点; closure = review 后; implement 内禁止第二次全量; 中间阶段用 `targeted-set-v1`), creating an OSOT pointer-not-copy tension with FR-015/FR-023 (CHK034).
  - locations: REQ:274 (FR-022); REQ:258 (FR-015); REQ:275 (FR-023); CHKQ:80 (CHK034)
  - evidence: FR-022 "（baseline = implement 起点；closure = review 后；implement 内禁止第二次全量；中间阶段用 `targeted-set-v1`）"; CHK034 "这些是 owner `efficiency-model.md` §2.1 的规则正文；该摘要与 FR-015/FR-023 的 OSOT pointer-not-copy 纪律是否冲突，还是视为允许的指针式摘要？".
  - propagation_surface: none

- id: a1-F037 | severity: LOW | category: B | artifact: REQ:275 (FR-023)
  - claim: FR-023 requires "核心概念与关键流程" bilingual rendering without enumerating which terms/flows count as core concepts, does not name applicability to human-facing outputs (owner page/docs/checker output), and gives no date format/locus for "计数、路径与行号 MUST 以实测为准并标注日期".
  - locations: REQ:275 (FR-023); REQ:365 (SC-010); CHKQ:90 (CHK038)
  - evidence: FR-023 "新增规范正文的核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现；面向人的消息遵守 User-Facing Comprehension；... 计数、路径与行号 MUST 以实测为准并标注日期（不虚构）"; CHK038 asks 哪些术语/流程算核心概念、适用面是否点名、日期格式与落点是否写明.
  - propagation_surface: SC-010 acceptance criterion + owner-doc/docs writing

- id: a1-F038 | severity: LOW | category: C | artifact: REQ:275 (FR-023)
  - claim: FR-023 embeds the dated stage fact "requirements 阶段为文档型阶段，测试预算记 not-run-docs-only" as a normative FR without clarifying whether it generalizes to later docs-type stages (A-15 / CHK040); RS-002 names account-clause-coverage.py argparse as the sole interface source with no pinned version or re-adjudication condition if the interface changes.
  - locations: REQ:275 (FR-023); REQ:325 (RS-002); REQ:316 (A-15); CHKQ:95 (CHK040)
  - evidence: FR-023 "requirements 阶段为文档型阶段，测试预算记 `not-run-docs-only`"; RS-002 Pin "脚本 argparse 声明位置参数与 `--spec-dir`（实测 2026-12-16：`--spec` rc=2、`--spec-dir` rc=0）" with no re-adjudication condition; CHK040 asks both questions.
  - propagation_surface: none

- id: a1-F039 | severity: LOW | category: F | artifact: REQ:344-346 (Execution Premises)
  - claim: Requirements' EP table records EP-004 and EP-006 as `unverified` (Decision `—`) while CHKQ records plan measured only EP-003 `unverified` (5 verified, including EP-004/EP-006); REQ declares plan owns Status/Decision authority but does not mark its table as a dated snapshot, so stale statuses can mislead readers.
  - locations: REQ:337 (section owner note); REQ:344 (EP-004); REQ:346 (EP-006); CHKQ:7; CHKQ:94 (CHK039)
  - evidence: REQ:337 "这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量"; REQ:344/346 end "| unverified | — |"; CHKQ:7 "Execution Premises 6 行：5 verified + EP-003 unverified"; CHK039 asks whether old statuses are marked as dated snapshot.
  - propagation_surface: none

## Checklist coverage & accountability (H)

- CHK1 (`checklists/requirements.md`): 17 items, 17 `[x]`, 0 unchecked, 0 `[Gap]` — no accountability action required.
- CHKQ (`checklists/requirements-quality-2026-12-16.md`): 40 items, 40 unchecked, 4 `[Gap]`-tagged items.
- Gap accountability (machine-checkable markers): CHK005 disposition: raised-as-finding a1-F006; CHK007 disposition: raised-as-finding a1-F007; CHK028 disposition: raised-as-finding a1-F008; CHK030 disposition: raised-as-finding a1-F009. Counts: unchecked [Gap] = 4, raised = 4, undispositioned = 0.
- Covered-by dispositions (not raised as findings): CHK011 disposition: covered-by REQ:246 (FR-009 defines "上一轮 ledger 的每个 ID MUST 在第 N+1 轮出现" and Carried over = 两轮均出现且无有效 fixed 证据 → rejected/deferred classify mechanically; cumulative retention follows by induction); CHK019 disposition: covered-by REQ:238 (FR-004 "获准写面仅限") + REQ:220 (Edge Cases "不写任何文件"); CHK021 disposition: covered-by REQ:238 + REQ:220 (allowed set closed; SC-004 REQ:359 supplies byte-compare/path-list check as enforcement reading).
- Raised checklist map: CHK001,CHK002→a1-F001; CHK003,CHK022→a1-F003; CHK004→a1-F016; CHK006→a1-F010; CHK008→a1-F012; CHK009→a1-F013; CHK010→a1-F014; CHK012→a1-F004; CHK013→a1-F017; CHK014→a1-F018; CHK015→a1-F034; CHK016→a1-F019; CHK017→a1-F020; CHK018→a1-F021; CHK020→a1-F033; CHK023→a1-F027; CHK024→a1-F026; CHK025→a1-F028; CHK026→a1-F022; CHK027,CHK032→a1-F023; CHK029→a1-F030; CHK031→a1-F024; CHK033→a1-F032; CHK034→a1-F036; CHK035→a1-F029; CHK036→a1-F031; CHK037→a1-F005; CHK038→a1-F037; CHK039→a1-F039; CHK040→a1-F038.

## Coverage & linkage summary

- Coverage: 23 FR each carries a `**可复算判据**` (grep count 23) and maps to at least one SC/US carrier; SC 10 (Path final 3 / supporting 7); no unmapped FR found in-domain.
- Feature linkage (G): 0 findings. Evidence: Feature ID/Name match across REQ:16-17, FI:137, FD:3-4; status Planned in FI:137 and FD:6; Total Features 121 (FI:7) matches A-11 (REQ:312 "120 → 121"); latest tasks-stage readings present in FI:6, FD:8 and FD:97; CHKQ:100 also records "Total Features 121 / 121 数据行" and both carriers Planned. Binding preserved 126 per REQ:30 / A-10 / REQ:400.
- Cross-domain boundaries (not used as judgment basis): D (constitution alignment) not adjudicable without `constitution.md`; I (Decision Tension judged object = `plan.md`) not in this read domain; artifacts referenced in REQ but outside domain (test-evidence files, plan/contracts/data-model, source files) were not read or relied on.
- Severity counts: CRITICAL 0 / HIGH 5 (a1-F001..a1-F005) / MEDIUM 27 (a1-F006..a1-F032) / LOW 7 (a1-F033..a1-F039). Total 39 (limit 50).

未发现异常
