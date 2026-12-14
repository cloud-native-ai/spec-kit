# Analyze r3-a1 Findings — line 125-gitignore-discipline / run r20261214T125243Z-125a / package analyze-r3-a1

**Scope**: read-only full re-run over the file-disjoint read domain: `.specify/specs/125-gitignore-discipline/requirements.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-14.md`, `.specify/features.md`, `.specify/features/125-gitignore-discipline.md`; Round-2 residue reference only: `test-evidence/analyze/r2-a1-findings.md`. Out-of-domain matters are marked `cross-domain` and not used as evidence.
**Method**: Round 2 repairs touched 3/3 declared domains (>half) → full re-run mandatory; full severity set (C/H/M/L) re-adjudicated; passes A/B/C/D/E/F/G/I + H re-run. No existing file modified; all counts recomputed from the read domain.
**Verdict**: CRITICAL 0 · HIGH 0 · MEDIUM 25 · LOW 9 · total 34 (carried over 32; new 2; 1 Round-2 finding fixed and closed). No CRITICAL/HIGH → independent validation wave not triggered.

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 25 |
| LOW | 9 |
| **Total** | **34** |

- **Category counts**: ambiguity 14 · underspecification 7 · coverage 6 · inconsistency 6 · feature-linkage 1 · duplication 0 · constitution 0 (constitution body `cross-domain`).
- **Rerun delta**: Fixed since Round 2 = r2-a1-F018 (feature detail:78 now 「包含且仅含五项（不增不减）」, aligned with FR-015:226 and A-07:268). New since Round 2 = r3-a1-F033 (feature detail `--no-index` wording diverges from requirements FR-014:222 / Clarifications:364) and r3-a1-F034 (feature detail:35 authorization-record carrier adds `notes/` and drops 「带日期」 vs FR-015:226 / Clarifications:365). All other Round-2 findings carried over (severity re-adjudicated).
- **Domain notes**: coverage/plan/task/contract passes are outside this file-disjoint read domain (`cross-domain`); pass I judged object `plan.md` is `cross-domain`; pass D constitution body is `cross-domain`; zero-finding-floor sample rests `cross-domain`.

## Round-1/2 HIGH resolution re-confirmation

- **a1-F005 (FR-006 creation exits) — remains resolved**: requirements.md:208 has exactly three named creation paths ①–③ + 「MUST NOT 存在第四出口」; US2 AS1 :99 aligned; the only remaining 「显式授权」 occurrence is the negation 「无「显式授权」类创建出口」 (:208).
- **a1-F019 (FR-015 closed exception set) — remains resolved**: requirements.md:226 「包含且仅包含以下五项 ... MUST NOT 存在第六项」; A-07 :268 「包含且仅包含该五项，不增不减」; feature detail:78 now 「包含且仅含五项（不增不减）」 (closes Round-2 residue r2-a1-F018).
- **a1-F031 (SC-009 allowed-delta) — remains resolved**: requirements.md:325 pins baseline `aaccec31d`, 33 named members ∪ C-23 evidence-sink class (enumerated dirs/files), enumerated structural invariants, violation-count criterion.
- Round-2 confirmed-HIGH wording-sync loci in-domain (detail:34, :35, :78, :80) are present; FR-015 closed wording is synced; remaining wording divergences at detail:34/:35/:80 vs requirements are recorded as new MEDIUM findings r3-a1-F033 / r3-a1-F034 (they do not reopen the resolved HIGH loci).

## Checklist accountability (pass H)

- Unchecked `[Gap]` items in `checklists/requirements-quality-2026-12-14.md`: **2** (CHK011 line 33, CHK019 line 47).
- `CHK011 disposition: raised-as-finding r3-a1-F006`
- `CHK019 disposition: raised-as-finding r3-a1-F015`
- Count: unchecked 2 · unraised 0 · undispositioned 0 → gate-blocking residual = 0.
- Non-Gap unchecked CHK mapping: CHK001→F001, CHK002→F002, CHK003→F003, CHK004/006→F004, CHK005 resolved (numbers/title consistent), CHK007/008→F023, CHK009→F009, CHK010→F007, CHK011→F006, CHK012→F008, CHK013→F005, CHK014→F010, CHK015→F011, CHK016→F012, CHK017→F013, CHK018→F014, CHK019→F015, CHK020 covered by requirements fix (FR-015:226), CHK021→F018, CHK022→F019, CHK023→F020, CHK024→F021, CHK025→F016, CHK026/027→F017, CHK028→F022, CHK029/030→F024, CHK031→F025, CHK032→F026, CHK033→F027, CHK034→F028, CHK035→F012/F023, CHK036/037/038 covered by SC-009:325 fix, CHK039→F029, CHK040→F030.
- `checklists/requirements.md`: 17 items, 17 `[x]`, 0 `[ ]`, no `Gap` tag (corrects the Round-2 report's "40/40 checked" figure).

## Findings

- **r3-a1-F001** · MEDIUM · ambiguity · origin: r2-a1-F001 (carried over) · **propagation_surface**: SC-008 acceptance evidence / re-verification (`需求 → 证据`)
  - **artifact**: `requirements.md:200` (FR-001), `:324` (SC-008), `:262` (A-01); `checklists/requirements-quality-2026-12-14.md:17` (CHK001)
  - **statement**: Verbatim comparison referent 「派发简报 §1」 is a transient dispatch artifact with no durable path, fingerprint, or pinned quote/hash in requirements; SC-008 cannot be re-computed after the sanctioned temp root is cleaned.
  - **evidence**: FR-001 requires 「`**Input**` 引文与简报 §1 逐字符相等」; SC-008 cites only `test-evidence/verbatim-check.txt`; `**Input**` line 8 payload is 182 chars and no requirement pins length/hash; CHK001 records the brief lives under `.specify/.tmp/sdd-loop/tmp/...`.
- **r3-a1-F002** · LOW · ambiguity · origin: r2-a1-F002 (carried over) · **propagation_surface**: SC-008 verification script (`证据复算`)
  - **artifact**: `requirements.md:8`, `:200`, `:324`; `checklists/requirements-quality-2026-12-14.md:18` (CHK002)
  - **statement**: The compared payload window is undefined: whether `User description: "..."` prefix, enclosing quotes, trailing punctuation, and surrounding whitespace are inside the 「逐字符相等」 comparison is left to convention.
  - **evidence**: Line 8 begins `**Input**: User description: "需要在constitution...` and ends `...这些现象."`; FR-001 states 「引文」 without defining boundaries or normalization.
- **r3-a1-F003** · LOW · coverage · origin: r2-a1-F003 (carried over) · **propagation_surface**: downstream wording checks (`需求 → 下游制品`)
  - **artifact**: `requirements.md:31`, `:200` (FR-001), `:262` (A-01); `checklists/requirements-quality-2026-12-14.md:19` (CHK003)
  - **statement**: Fidelity obligations outside `**Input**` are unbounded: no requirement says whether Overview/Edge Cases/summaries must preserve the `@.gitignore` literal or keep a fidelity ledger.
  - **evidence**: Only line 8 carries `@.gitignore`; Overview line 31 normalizes to 「`.gitignore` 包含的临时文件」; FR-001's verbatim duty is scoped to `**Input**` only.
- **r3-a1-F004** · MEDIUM · coverage · origin: r2-a1-F004 (carried over) · **propagation_surface**: SC-001 structural guard / implementation tests (`成功判据 → 守卫`)
  - **artifact**: `requirements.md:201` (FR-002), `:317` (SC-001), `:221` (FR-013 clarify); `checklists/requirements-quality-2026-12-14.md:23-25` (CHK004/CHK006)
  - **statement**: FR-002 principle-block constraints (colon-ending claim, 3–6 MUST bullets, `Rationale:` 1–4 sentences, line width <100 chars, no enumeration of five exceptions, zero-new-mechanism sentence) map to no SC-001 acceptance criterion or FR-013 structural assertion; SC-001 can stay green while they are violated.
  - **evidence**: FR-002 clarify lists the house structure; SC-001 criterion enumerates only 「权威载体 + 硬禁止 + 两个校验点 + 指针」; FR-013 clarify structural assertions list only existence of principle/section, resolvable pointers, definition-point count = 1.
- **r3-a1-F005** · MEDIUM · ambiguity · origin: r2-a1-F005 (carried over) · **propagation_surface**: `classify` decision order / guard fixtures (`接口 → 判定实现 → 测试`)
  - **artifact**: `requirements.md:210` (FR-008), `:222` (FR-014), `:318` (SC-002); `checklists/requirements-quality-2026-12-14.md:35` (CHK013)
  - **statement**: For a path both ignored and declared intended without recorded force-add authorization, FR-014's closed verdict set (`intended` allow vs `ignored` reject) states no predicate precedence; FR-008 forbids staging but the intersection label/order is unfixed and SC-002 omits the intersection case.
  - **evidence**: FR-014 clarify: 「逐路径输出封闭判决值 `intended` / `ignored-authorized`（放行）与 `ignored` / `unignored-undeclared`（拒绝）」; FR-008: 「被 `.gitignore` 匹配的路径在未记录强制添加授权时 MUST NOT 被暂存」; SC-002 (i)–(v) has no ignored∧intended combination.
- **r3-a1-F006** · MEDIUM · underspecification · origin: r2-a1-F006 (carried over) · **propagation_surface**: `classify` input contract / commit-producing flows (`需求 → 计划接口 → 任务`)
  - **artifact**: `requirements.md:208` (FR-006), `:210` (FR-008), `:222` (FR-014), `:253` (Key Entities); `checklists/requirements-quality-2026-12-14.md:33` (CHK011, `[Gap]`)
  - **statement**: 「本次声明的意图交付物集合」 is a mandatory gate input, but no requirement defines who declares it, when, in what carrier/record, or how non-script callers leave a reviewable declaration.
  - **evidence**: FR-008 requires every staged path be 「本次运行声明的意图交付物」; FR-014 consumes 「本次声明的意图交付物集合」 and an authorization file; Key Entities:253 defines Intended Deliverable conceptually only; no declaration carrier is named.
- **r3-a1-F007** · MEDIUM · coverage · origin: r2-a1-F007 (carried over) · **propagation_surface**: gate wiring coverage / compliance guard (`流程名单 → 任务覆盖 → 守卫`)
  - **artifact**: `requirements.md:210` (FR-008), `:222` (FR-014); `checklists/requirements-quality-2026-12-14.md:32` (CHK010)
  - **statement**: The member set of 「所有提交产出流程（命令、无人值守机制与收口）」 is not closed or enumerable; FR-014 exemplifies callers with 「等」, so a commit-producing flow skipping the pre-staging gate cannot be mechanically judged non-compliant.
  - **evidence**: FR-008: 「所有提交产出流程（命令、无人值守机制与收口）MUST 在暂存前判定候选路径集合」; FR-014 clarify: 「（`/speckit.implement`、`/speckit.review` 收口、sdd-loop-driver stage integrator 等产生提交的流程与无人值守机制）」; no closed roster in-domain.
- **r3-a1-F008** · LOW · ambiguity · origin: r2-a1-F008 (carried over) · **propagation_surface**: instructions stage-4 / scenario SC-003(5) (`流程 → 场景验证`)
  - **artifact**: `requirements.md:211` (FR-009), `:203` (FR-004), `:102` (US2 AS4); `checklists/requirements-quality-2026-12-14.md:34` (CHK012)
  - **statement**: FR-009 leaves 「工作项结束」 undefined (per phase/commit/session/run closeout), assigns no retention-note reviewer/carrier, and its 「按 `confirmation-gates` 自动执行并报告」 drifts from FR-004/US2 AS4 (「可逆清理自动执行、破坏性或治理保留动作仍按 confirmation-gates 治理」).
  - **evidence**: FR-009: 「临时/scratch 物 MUST 在工作项结束时清理...清理属可逆动作，按 `confirmation-gates` 自动执行并报告」; FR-004: 「可逆清理自动执行、破坏性或治理保留动作仍按 `confirmation-gates` 治理」; US2 AS4:102 same as FR-004.
- **r3-a1-F009** · LOW · ambiguity · origin: r2-a1-F009 (carried over) · **propagation_surface**: instructions structure guard / SC-001 (`需求 → 结构守卫`)
  - **artifact**: `requirements.md:207` (FR-005), `:317` (SC-001); `checklists/requirements-quality-2026-12-14.md:31` (CHK009)
  - **statement**: FR-005's 「MUST NOT 复述其他 owner 的规则表/阈值/枚举」 has no mechanical boundary in requirements (what is summary vs restatement); SC-001 only requires locate/structure, so a restatement could pass.
  - **evidence**: FR-005 wording; SC-001 criterion requires section existence, four stages, pointers and count=1 only; no token/heading criterion in-domain.
- **r3-a1-F010** · MEDIUM · underspecification · origin: r2-a1-F010 (carried over) · **propagation_surface**: SC-005 search/guard criterion (`成功判据 → 守卫`)
  - **artifact**: `requirements.md:215` (FR-010), `:321` (SC-005); `checklists/requirements-quality-2026-12-14.md:39` (CHK014)
  - **statement**: 「完整规则正文的定义点计数 = 1」 / 「规则正文出现处计数 = 1」 lacks an operational counted surface/unit; a paraphrased duplicate without owner-page headings could bypass the count.
  - **evidence**: FR-010: 「定义点计数 MUST = 1...可复算判据：规则正文出现处计数 = 1」; SC-005: 「完整规则正文在仓内定义点计数 = 1（owner 页）...证据指针：检索命令输出与守卫输出」; no counted surface/heading set defined.
- **r3-a1-F011** · LOW · ambiguity · origin: r2-a1-F011 (carried over) · **propagation_surface**: implementation pointer literals / structural guard (`需求 → 守卫`)
  - **artifact**: `requirements.md:215` (FR-010), `:257`, `:263` (A-02), `:363`; `checklists/requirements-quality-2026-12-14.md:40` (CHK015)
  - **statement**: FR-010 still says owner-page location 「由 clarify/plan 裁定」 although clarify fixed it; text states no normative precedence, and two path spellings coexist (`shared/guidelines/gitignore-discipline.md` source vs `.specify/shared/guidelines/gitignore-discipline.md` runtime pointer), leaving the exact literal a guard matches ambiguous.
  - **evidence**: FR-010: 「owner 页的最终落点（默认新建 `shared/guidelines/gitignore-discipline.md` 及其 `.specify/shared/guidelines/` 镜像，见 A-02）由 clarify/plan 裁定」; A-02 remains default-framed; Clarifications Q2:363 fixes source+mirror; FR-002 clarify:201 names pointer `.specify/shared/guidelines/gitignore-discipline.md`.
- **r3-a1-F012** · MEDIUM · ambiguity · origin: r2-a1-F012 (carried over) · **propagation_surface**: SC-009 allowed-delta / SC-005 owner-boundary guard (`需求 → 范围判据 → 守卫`)
  - **artifact**: `requirements.md:216` (FR-011), `:325` (SC-009), `:363`; `checklists/requirements-quality-2026-12-14.md:41` (CHK016)
  - **statement**: The allowed edit set for existing owner pages is not closed: FR-011 allows pointer additions 「需要交叉引用时只做指针加法」 (potentially any owner page) while clarify names only one forced edit (`artifact-commit-step.md` one pointer line); the pointer's required content (owner path + gate invocation) and whether zero-rewrite is byte-level are unspecified.
  - **evidence**: FR-011: 「既有 owner 页 MUST NOT 被改写来复制新规则正文；需要交叉引用时只做指针加法」; clarify:363: 「唯一强制的既有 owner 页编辑是 `shared/workflow/artifact-commit-step.md` 的 `## The step` 暂存步前追加一行指向 owner 页/门控的指针（纯加法、不改既有步骤文本）」; SC-009:325 names allowed set via plan members/evidence class only.
- **r3-a1-F013** · MEDIUM · underspecification · origin: r2-a1-F013 (carried over) · **propagation_surface**: gate input validation / interface tests (`接口需求 → 契约 → 测试`)
  - **artifact**: `requirements.md:222` (FR-014); `checklists/requirements-quality-2026-12-14.md:45` (CHK017)
  - **statement**: FR-014 defines 「输入/环境错误退出 2」 but contains no valid-input condition set for candidate paths or error taxonomy; the input-error branch has no requirement-level definition.
  - **evidence**: FR-014 says only 「输入/环境错误退出 2」; in-domain requirements never mention non-empty, repo-root-relative POSIX, leading `/`, `..` segments, or trailing `/` constraints.
- **r3-a1-F014** · MEDIUM · ambiguity · origin: r2-a1-F014 (carried over) · **propagation_surface**: gate interface contract / caller error handling (`接口 → 调用方 → 守卫`)
  - **artifact**: `requirements.md:222` (FR-014), `:228` (FR-017), `:364`; `checklists/requirements-quality-2026-12-14.md:46` (CHK018)
  - **statement**: Non-git degradation and other input/environment errors are conflated on exit code 2 for `classify`; the requirement states no `classify` non-git output token, no caller discrimination of non-git from other exit-2 errors, no prohibition on stdout allow verdicts, and `check-ignore`'s non-git exit is only unpinned 「非 0」.
  - **evidence**: FR-014 clarify: 「`check-ignore`（...输出封闭三值 `ignored` / `not-ignored` / `non-git`，分别退出 0 / 1 / 非 0 显式降级）」; `classify` 「全放行退出 0、任一拒绝退出 1、输入/环境错误退出 2」; no classify non-git token/exit mapping.
- **r3-a1-F015** · MEDIUM · underspecification · origin: r2-a1-F015 (carried over) · **propagation_surface**: non-git flow behavior / SC-006 evidence (`需求 → 流程 → 证据`)
  - **artifact**: `requirements.md:228` (FR-017), `:322` (SC-006); `checklists/requirements-quality-2026-12-14.md:47` (CHK019, `[Gap]`)
  - **statement**: FR-017 defines neither what a commit/staging flow does after non-git degradation (block staging/commit vs proceed with sanctioned roots/declared rules) nor the carrier where the explicit degradation declaration is recorded (stderr, session record, stage evidence); SC-006 requires 「显式降级」 without a recordable surface.
  - **evidence**: FR-017: 「流程 MUST 显式声明该事实并降级（仅使用受制裁根/声明规则，MUST NOT 伪造「已通过检查」的读数）」; SC-006: 「非 git 上下文显式降级、不产生假绿」; no carrier or post-degradation flow verdict.
- **r3-a1-F016** · MEDIUM · coverage · origin: r2-a1-F016 (carried over) · **propagation_surface**: guard fixture coverage / SC-002 (`边界 → 守卫断言`)
  - **artifact**: `requirements.md:179`, `:189`, `:190` (Edge Cases), `:221` (FR-013), `:318` (SC-002); `checklists/requirements-quality-2026-12-14.md:59` (CHK025)
  - **statement**: Edge Cases record negation/nested `.gitignore`/`.git/info/exclude`/global excludes, space/non-ASCII path quoting, and worktree/submodule fixtures, but FR-013's minimal guard set and SC-002 do not state whether these are mandatory guard assertions; only worktree is named in the clarify fixture sentence.
  - **evidence**: Edge Cases lines 179/189/190; FR-013 clarify minimal set includes (a)–(e) + FR-015/016/017 cases + structure assertions + 「fixture ...覆盖 worktree 形态」; SC-002 (i)–(v) omits negation/nested/exclude/non-ASCII.
- **r3-a1-F017** · LOW · underspecification · origin: r2-a1-F017 (carried over) · **propagation_surface**: guard test assertions (`需求 → 守卫测试`)
  - **artifact**: `requirements.md:221` (FR-013), `:222` (FR-014), `:318-319` (SC-002/SC-003), `:366`; `checklists/requirements-quality-2026-12-14.md:60-61` (CHK026/CHK027)
  - **statement**: 「确定性、无网络」 has no measurable criteria (same input twice identical output, zero disk writes, no time/random dependence); the red/green case list lacks per-case expected verdict/exit-code mapping and explicit negative cases for missing/incomplete/self authorization.
  - **evidence**: FR-013: 「守卫 MUST 确定性、无网络、经唯一测试入口运行」; FR-014: 「零写盘、无网络」; clarify minimal set names cases but gives no expected verdict/exit table; FR-015 requires missing/incomplete/self authorization rejected but no explicit guard case lists it.
- **r3-a1-F018** · MEDIUM · ambiguity · origin: r2-a1-F019 (carried over) · **propagation_surface**: owner-page exception conditions / guard fixtures (`规则正文 → 守卫`)
  - **artifact**: `requirements.md:226` (FR-015(1)), `:180`, `:185` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:52` (CHK021)
  - **statement**: Atomic-write temp exception is not decidable: 「点号前缀或临时后缀」 has no closed prefix/suffix list, 「同一操作内」 has no boundary, and 「未清理的残留即违规」 reads as unconditional while Edge Cases say only candidate-to-be-staged paths are gate-blocked and existing unignored untracked files are findings not blocking unrelated commits.
  - **evidence**: FR-015(1): 「与目标同目录、点号前缀或临时后缀，且在同一操作内被 rename 或删除；未清理的残留即违规」; Edge Cases:180 「只有「将被暂存/提交的候选路径」受门控阻断；工作树里既有的未忽略未跟踪文件报告为 finding」; :185 「入暂存前须被门控拦截或清理」.
- **r3-a1-F019** · MEDIUM · inconsistency · origin: r2-a1-F020 (carried over) · **propagation_surface**: owner-page exception/edge-case boundary / guard (`规则正文 → 守卫`)
  - **artifact**: `requirements.md:226` (FR-015(2) + clarify), `:186` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:53` (CHK022)
  - **statement**: Exception (2) lists 「构建工具 staging、第三方工具运行目录」 as library/OS-managed temporary directories where `.gitignore` does not apply, while Edge Cases require build artifacts/cache directories MUST be covered by `.gitignore`; an in-repo unignored build staging directory satisfies both with no boundary excluding in-repo staging.
  - **evidence**: FR-015(2): 「库/OS 管理的临时目录：如 `tempfile.TemporaryDirectory()`、构建工具 staging、第三方工具运行目录」; FR-015 clarify: 「(2) 库/OS 临时目录与 (5) 仓外路径不适用 `.gitignore`」; Edge Cases:186 「生成物/依赖缓存按 `directory-governance.md` § 3 豁免登记，但 MUST 被 `.gitignore` 覆盖」.
- **r3-a1-F020** · MEDIUM · ambiguity · origin: r2-a1-F021 (carried over) · **propagation_surface**: owner-page exception membership / guard (`规则正文 → 守卫`)
  - **artifact**: `requirements.md:226` (FR-015(3)), `:184` (Edge Cases), `:153` (US5 AS3); `checklists/requirements-quality-2026-12-14.md:54` (CHK023)
  - **statement**: Dated/versioned-records exception is open-ended (「evidence、verification、review、history 等」) inside a closed exception set, with no membership criterion (date in name vs directory vs content) and 「等」 opens the set; FR-015(3) says records MUST NOT be hidden by `.gitignore` while Edge Cases allow 「修正规则或走显式授权」 (force-add retains ignore match) with no chooser defined.
  - **evidence**: FR-015(3): 「带日期/版本化的记录：evidence、verification、review、history 等有意被跟踪的记录不是 scratch，MUST NOT 被 `.gitignore` 隐藏」; Edge Cases:184 「若被宽泛忽略规则匹配，须修正规则或走 FR-015(4) 的具名授权记录（显式 `git add -f`），不得让重要记录被隐藏」.
- **r3-a1-F021** · MEDIUM · ambiguity · origin: r2-a1-F022 (carried over) · **propagation_surface**: gate authorization validation / guard (`规则正文 → 门控实现 → 守卫`)
  - **artifact**: `requirements.md:226` (FR-015(4) clarify), `:269` (A-08), `:365`, `:192` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:55` (CHK024)
  - **statement**: Authorization validity threshold is not decidable: 「有权裁定」 has no criterion beyond named ruling + path (who qualifies, accepted quote/pointer form), duplicate records for the same path are unspecified, and the record carrier is existing dated surfaces (`test-evidence/` or session/closeout) while the gate reads a single `--authorization-file`, leaving multi-surface/serialization/aggregation semantics unbounded.
  - **evidence**: FR-015 clarify: 「`authority`（`user` 及引文/指针，或运行记录中具名的有权裁定及其记录路径；agent 自我判定不是合法值）...一项一记录，落在当前运行既有的带日期记录面...门控经 `--authorization-file` 读取」; Edge Cases:192 rejects incomplete/self-authorized records; detail:80 adds plan-stage `user:`/`record:` syntax only.
- **r3-a1-F022** · MEDIUM · underspecification · origin: r2-a1-F023 (carried over) · **propagation_surface**: SC-007 verification gate / tasks evidence (`成功判据 → 验证流程`)
  - **artifact**: `requirements.md:217` (FR-012), `:234` (FR-020), `:237` (FR-023), `:323` (SC-007); `checklists/requirements-quality-2026-12-14.md:62` (CHK028)
  - **statement**: 「相对冻结基线零新增失败」 and 「断言未被削弱」 name no baseline artifact/path, freeze time/owner, or weakening criterion (test-name set vs assertion count vs diff form); SC-007 names `comm -13` but not where the frozen baseline lives.
  - **evidence**: FR-012: 「既有守卫测试的断言 MUST NOT 被削弱」; FR-023: 「失败名集合差 `comm -13` 为空」; SC-007: 「相对冻结基线零新增失败/违规...判据：失败名集合差 `comm -13` 为空 + scanner 读数 + `cmp`」; no baseline file name in requirements.
- **r3-a1-F023** · MEDIUM · inconsistency · origin: r2-a1-F024 (carried over) · **propagation_surface**: pin update tasks / guard tests SC-004/SC-007 (`需求 → 计划 → 任务`)
  - **artifact**: `requirements.md:234` (FR-020), `:48`, `:55`; `.specify/features/125-gitignore-discipline.md:45`, `:47`; `checklists/requirements-quality-2026-12-14.md:26-27` (CHK007/CHK008)
  - **statement**: FR-020 scopes pin updates to two guard modules and its parenthetical names only `test_constitution_double_landing.py` and `test_fast_fail_discipline.py`, while in-domain feature detail records Fact Impact Sweep affected 4 test files / 6 fact entries (adding `test_pinning_distribution.py` section pins 42/43→43/44 and `test_script_interface_contract.py::test_c26` MUST-include count 14→18); requirements give no rule for pre-existing stale pins or whether re-pinning counts as not weakening.
  - **evidence**: FR-020: 「两守卫模块相对基线零新增失败且计数与两侧实际一致」; detail:45 lists four affected test files; detail:47 discloses `test_c26` stale 14 vs actual 17 re-pinned to 18; requirements:48 records instructions sections live 43 / template 42.
- **r3-a1-F024** · MEDIUM · ambiguity · origin: r2-a1-F025 (carried over) · **propagation_surface**: SC-009 allowed-delta set / scope closure (`需求 → 范围判据`)
  - **artifact**: `requirements.md:233` (FR-019), `:216` (FR-011), `:234` (FR-020); `checklists/requirements-quality-2026-12-14.md:66-67` (CHK029/CHK030)
  - **statement**: FR-019's framework-source enumeration reads as a closed dash list yet omits other framework sources this line edits (`shared/workflow/artifact-commit-step.md` by FR-011, `skills/internal/manage-constitution/SKILL.md` by FR-020); it states neither whether the list is exhaustive nor the trigger for 「必要的」 gitignore-template adjustment nor the same-pass byte-identical obligation.
  - **evidence**: FR-019: 「新规则 MUST 落在框架源——`templates/constitution-template.md`、`templates/instructions-template.md`、owner 页源、必要的 `templates/gitignore-specify-template` 调整——」; FR-011:216 and FR-020:234 edit the two omitted sources; byte-identical appears only at FR-012:217 and SC-007:323.
- **r3-a1-F025** · MEDIUM · inconsistency · origin: r2-a1-F026 (carried over) · **propagation_surface**: SC-004 init fixture assertions (`成功判据 → 测试`)
  - **artifact**: `requirements.md:233` (FR-019), `:320` (SC-004), `:170` (US6 AS1); `checklists/requirements-quality-2026-12-14.md:68` (CHK031)
  - **statement**: Fresh-init receipt obligation has two strengths for the same object: FR-019 and US6 AS1 require the project to receive the owner page, while SC-004 weakens this to 「owner 页（或指向）」 without defining a sufficient pointer form; SC-004 can pass without owner page installed.
  - **evidence**: FR-019: 「fresh init fixture 收到原则/流程/owner 页与 `.specify/.gitignore`」; US6 AS1:170 same; SC-004:320 「收到模板化原则、流程章节、owner 页（或指向）与 `.specify/.gitignore`」.
- **r3-a1-F026** · LOW · coverage · origin: r2-a1-F027 (carried over) · **propagation_surface**: RS-004 acceptance traceability (`能力验收 → 成功判据`)
  - **artifact**: `requirements.md:286` (RS-004), `:317` (SC-001), `:320` (SC-004), `:237` (FR-023); `checklists/requirements-quality-2026-12-14.md:69` (CHK032)
  - **statement**: RS-004's Joint acceptance asserts 「live instructions 与模板同时携带新章节；刷新不丢失既有节（SC-001、SC-004）」, but neither SC-001 nor SC-004 (nor FR-005) defines a no-loss criterion for refresh; FR-023's self-hosting closure also omits live-side `manage-constitution` skill / shared-mirror consistency.
  - **evidence**: RS-004:286 quote with cited SC-001/SC-004; SC-001:317 and SC-004:320 contain no no-loss condition; FR-023:237 names only live constitution/instructions vs sources/mirrors.
- **r3-a1-F027** · MEDIUM · ambiguity · origin: r2-a1-F028 (carried over) · **propagation_surface**: scope closure / SC-009 (`需求 → 范围判据`)
  - **artifact**: `requirements.md:229` (FR-018), `:241-247` (Out of Scope), `:235` (FR-021); `checklists/requirements-quality-2026-12-14.md:73` (CHK033)
  - **statement**: FR-018's 「流程驱动」 vs 「非流程驱动」 boundary is illustrative (「如 git-utils 的保存命令文档、todo/implement 的待确认命令文本」) with no classification criterion; exemption and constrained sets are not exhaustive, so scope closure SC-009 cannot decide borderline staging references.
  - **evidence**: FR-018: 「既有非流程驱动的宽暂存引用（如...）不在本线改写范围内；本线约束的是流程驱动产物提交（`artifact-commit-step` 是唯一 owner 的提交步骤）」; Out of Scope:246 repeats examples without criterion.
- **r3-a1-F028** · MEDIUM · ambiguity · origin: r2-a1-F029 (carried over) · **propagation_surface**: SC-010 acceptance / scope guard (`成功判据 → 验证`)
  - **artifact**: `requirements.md:235` (FR-021), `:222` (FR-014 clarify), `:266` (A-05), `:326` (SC-010); `checklists/requirements-quality-2026-12-14.md:74` (CHK034)
  - **statement**: Zero-new-mechanism terms (「第二套分类数据文件」, 「linter 服务」, 「登记系统」) are not defined to structured search (test fixture data, whitelist/rule tables, config files unclassified), SC-010's 「结构化搜索」 names no patterns/classes; and FR-021 says 「守卫复用既有 `run-tests.sh` 与既有脚本面」 while FR-014 clarify establishes new `scripts/python/gitignore-gate.py`, leaving whether a new read-only script is permitted ambiguous.
  - **evidence**: FR-021: 「本特性 MUST NOT 新增守护进程、常驻服务、linter 服务、跟踪/登记系统或第二套分类数据文件（宪法 IX）；守卫复用既有 `run-tests.sh` 与既有脚本面」; FR-014 clarify: 「判定载体定为只读确定性脚本 `scripts/python/gitignore-gate.py`」; SC-010: 「无新增守护进程/服务/linter/登记系统/第二分类数据文件（结构化搜索与守卫断言）」.
- **r3-a1-F029** · LOW · inconsistency · origin: r2-a1-F030 (carried over) · **propagation_surface**: requirements↔plan traceability reading (`需求 → 计划 阅读一致性`)
  - **artifact**: `requirements.md:298`, `:303-307` (Execution Premises); `.specify/features/125-gitignore-discipline.md:43`, `:46`, `:113`; `checklists/requirements-quality-2026-12-14.md:85` (CHK039)
  - **statement**: Requirements Execution Premises table still records EP-003/EP-004/EP-006 as `unverified` while in-domain feature detail records plan readings 「EP-001…EP-006 全部 verified」; requirements says plan owns authoritative readings but the table is not marked as a dated snapshot, leaving two in-domain carriers with conflicting status values.
  - **evidence**: requirements:304/305/307 「unverified」; :298 「权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量」; detail:43 and :46 「EP-001…EP-006 全部 verified」; detail:113 plan row 「EP-001…EP-006 verified」.
- **r3-a1-F030** · MEDIUM · underspecification · origin: r2-a1-F031 (carried over) · **propagation_surface**: runtime dependency contract / downstream compatibility (`依赖边界 → 分发`)
  - **artifact**: `requirements.md:284` (RS-002), `:283` (RS-001), `:51`, `:303`/`:307`; `checklists/requirements-quality-2026-12-14.md:86` (CHK040)
  - **statement**: RS-002 pins measured `git --version 2.43.5` as a dated measurement, not a minimum supported version; requirements state 「零新增依赖」 with no minimum git version or compatibility/fallback policy for `git check-ignore --stdin -z` across downstream projects, unlike RS-001's explicit `requires-python = ">=3.8"` floor.
  - **evidence**: RS-001:283 「`pyproject.toml` 既有 `requires-python = \">=3.8\"`...零新增第三方依赖」; RS-002:284 「`git --version` 实测 `2.43.5`（2026-12-14）；零新增依赖」; line 51 records git version as measurement; no min-version/compat sentence.
- **r3-a1-F031** · LOW · feature-linkage · origin: r2-a1-F032 (carried over) · **propagation_surface**: none (registry metadata only; capped LOW)
  - **artifact**: `.specify/features.md:3` (header Last Updated), `:134` (125 row); `.specify/features/125-gitignore-discipline.md:8`, `:49-54`
  - **statement**: The features.md header notes only 「125 行追加 plan 读数」 while the 125 row carries a later tasks-stage entry (and the header claims 「表头与数据行同趟编辑」), so header freshness diverges from the row's latest stage record.
  - **evidence**: features.md:3 「125 行追加 plan 读数：状态 Draft → Planned；...表头与数据行同趟编辑」; line 134 row ends with `2026-12-14 (tasks: tasks.md 30 任务行 / 9 相位（Tests Mode ON，绿点 24/24）...状态保持 Planned)`; detail:8 Last Updated mentions tasks and detail:49-54 records tasks readings.
- **r3-a1-F032** · MEDIUM · coverage · origin: r2-a1-F033 (carried over) · **propagation_surface**: SC-006 acceptance / amendment guard (`成功判据 → 守卫`)
  - **artifact**: `requirements.md:226` (FR-015), `:322` (SC-006)
  - **statement**: FR-015 requires any exception amendment to satisfy two obligations — revise the owner page AND synchronously revise this section's closed wording — but SC-006's locatable check covers only owner-page revision (「增补例外须修订 owner 页的检查可定位」), leaving the closed-wording synchronization without an acceptance criterion; a half-applied amendment could pass SC-006.
  - **evidence**: FR-015:226 「任何例外增补 MUST 修订 owner 页并同步修订本节封闭措辞；MUST NOT 存在隐含例外、MUST NOT 存在第六项」; SC-006:322 「增补例外须修订 owner 页的检查可定位（承载：FR-015、FR-016、FR-017；判据：逐项 fixture 用例 + 降级读数 + owner 页封闭集断言；证据指针：守卫输出与场景证据）」 — no criterion for the closed-wording sync.
- **r3-a1-F033** · MEDIUM · inconsistency · origin: new in round 3 (introduced by Round-2 detail wording sync) · **propagation_surface**: requirements normative reading / re-verification of gate query form (`需求正文 → 复核与实现读数`)
  - **artifact**: `.specify/features/125-gitignore-discipline.md:34`, `:80`; `requirements.md:222` (FR-014 clarify), `:364` (Clarifications Q3), `:209` (FR-007), `:227` (FR-016)
  - **statement**: Feature detail's Clarify-stage summary (:34) and plan supplement (:80) state the gate query as `git check-ignore --no-index --stdin -z` (classify covers tracked/staged paths; a separate `tracked-ignored` finding scan), while requirements FR-014 clarify (:222) and Clarifications Q3 (:364) still record `git check-ignore --stdin -z` without `--no-index`; requirements neither carry the `--no-index` semantics nor the `tracked-ignored` finding scan, and detail's Clarify-stage record no longer matches the recorded clarify decision (FR-014 delegates only 「具体旗标拼写」 to plan).
  - **evidence**: detail:34 「`check-ignore`（`git check-ignore --no-index --stdin -z` → `ignored` / `not-ignored` / `non-git`）」; detail:80 「`classify` 用 `git check-ignore --no-index --stdin -z` 判候选（C-09/C-11 同一查询语义，覆盖已跟踪/已暂存路径）、另用同一 `--no-index` 查询单独扫描 `tracked-ignored` finding」; requirements:222 「(1) `check-ignore`（写入前校验）：经 `git check-ignore --stdin -z`...」; requirements:364 「动作 `check-ignore`（`git check-ignore --stdin -z` → ...）」; requirements:227 FR-016 only requires reporting 「发现时 MUST 作为 finding/异常呈现」 with no scan/query defined.
- **r3-a1-F034** · MEDIUM · inconsistency · origin: new in round 3 (introduced by Round-2 detail wording sync) · **propagation_surface**: requirements normative reading / authorization validation re-check (`需求正文 → 门控授权校验`)
  - **artifact**: `.specify/features/125-gitignore-discipline.md:35`; `requirements.md:226` (FR-015 clarify), `:365` (Clarifications Q4), `:325` (SC-009)
  - **statement**: Feature detail's Clarify-stage summary (:35) now says `git add -f` authorization records may land on 「本 spec 子树 `test-evidence/`、`notes/` 证据落点类文件或运行 session / closeout 记录」 and drops the 「带日期」 qualifier, while the requirements clarify ruling (FR-015:226) fixes the carrier as 「当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行的 session / closeout 记录，不新建存储）」 with no `notes/` surface; in requirements `notes/` appears only inside SC-009's scope-closure evidence-sink class (:325), not as an authorization-record carrier. Two carriers now state different carrier surfaces for the closed exception (4).
  - **evidence**: detail:35 「授权记录落在当前运行既有记录面（本 spec 子树 `test-evidence/`、`notes/` 证据落点类文件或运行 session / closeout 记录，不新建存储）」; requirements:226 「(4) [[STR-002]] 授权记录形态固定为——一项一记录，落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行的 session / closeout 记录，不新建存储）」; requirements:365 「当前运行既有的带日期记录面（阶段 `test-evidence/` 或运行 session/closeout 记录，不新建存储）」; requirements:325 SC-009 「C-23 证据落点类（`.specify/specs/125-gitignore-discipline/test-evidence/`、`.specify/specs/125-gitignore-discipline/notes/` 下全部文件与 ... `coverage-baseline.txt`...）」.

## Round-2 residue dispositions (r2-a1-findings.md, 33 findings)

Counts: **fixed 1 · deferred 32 · rejected 0**.

| Round-2 ID | Disposition | Reason / residue |
|---|---|---|
| r2-a1-F001 | deferred | unchanged; carried as r3-a1-F001 |
| r2-a1-F002 | deferred | unchanged; carried as r3-a1-F002 |
| r2-a1-F003 | deferred | unchanged; carried as r3-a1-F003 |
| r2-a1-F004 | deferred | unchanged; carried as r3-a1-F004 |
| r2-a1-F005 | deferred | unchanged; carried as r3-a1-F005 |
| r2-a1-F006 | deferred | unchanged; carried as r3-a1-F006 (CHK011 Gap) |
| r2-a1-F007 | deferred | unchanged; carried as r3-a1-F007 |
| r2-a1-F008 | deferred | unchanged; carried as r3-a1-F008 |
| r2-a1-F009 | deferred | unchanged; carried as r3-a1-F009 |
| r2-a1-F010 | deferred | unchanged; carried as r3-a1-F010 |
| r2-a1-F011 | deferred | unchanged; carried as r3-a1-F011 |
| r2-a1-F012 | deferred | unchanged; carried as r3-a1-F012 |
| r2-a1-F013 | deferred | unchanged; carried as r3-a1-F013 |
| r2-a1-F014 | deferred | unchanged; carried as r3-a1-F014 |
| r2-a1-F015 | deferred | unchanged; carried as r3-a1-F015 (CHK019 Gap) |
| r2-a1-F016 | deferred | unchanged; carried as r3-a1-F016 |
| r2-a1-F017 | deferred | unchanged; carried as r3-a1-F017 |
| r2-a1-F018 | fixed | feature detail:78 now reads 「例外封闭：包含且仅含五项（不增不减），增补须修订 owner 页（FR-015、A-07）」, matching FR-015:226 and A-07:268; residual closed. |
| r2-a1-F019 | deferred | unchanged; carried as r3-a1-F018 |
| r2-a1-F020 | deferred | unchanged; carried as r3-a1-F019 |
| r2-a1-F021 | deferred | unchanged; carried as r3-a1-F020 |
| r2-a1-F022 | deferred | requirements-layer ambiguity unchanged (detail:80 adds plan-stage `user:`/`record:` syntax only); carried as r3-a1-F021 |
| r2-a1-F023 | deferred | unchanged; carried as r3-a1-F022 |
| r2-a1-F024 | deferred | unchanged (detail:45/:47 still record 4 affected files / 6 entries); carried as r3-a1-F023 |
| r2-a1-F025 | deferred | unchanged; carried as r3-a1-F024 |
| r2-a1-F026 | deferred | unchanged; carried as r3-a1-F025 |
| r2-a1-F027 | deferred | unchanged; carried as r3-a1-F026 |
| r2-a1-F028 | deferred | unchanged; carried as r3-a1-F027 |
| r2-a1-F029 | deferred | unchanged; carried as r3-a1-F028 |
| r2-a1-F030 | deferred | unchanged (detail:43/:46/:113 still read verified); carried as r3-a1-F029 |
| r2-a1-F031 | deferred | unchanged; carried as r3-a1-F030 |
| r2-a1-F032 | deferred | unchanged (features.md:3 header still plan-only); carried as r3-a1-F031 |
| r2-a1-F033 | deferred | unchanged; carried as r3-a1-F032 |

## Recompute (read-domain only)

- `grep -c '^- \*\*FR-' requirements.md` → 23 FR; SC definitions 10 (SC-001…SC-010, lines 317–326; 10 more lines 330–339 are Measurement Sources).
- `checklists/requirements-quality-2026-12-14.md`: 40 `- [ ]` items; `Gap` tag on 2 lines (CHK011:33, CHK019:47). `checklists/requirements.md`: 17 `- [x]`, 0 `- [ ]`.
- `features.md`: `^| [0-9]` → 120 rows; header `Total Features`: 120; 125 row at line 134, status `Planned`; detail:6 `**Status**: Planned`; detail:8 Last Updated includes tasks.
- `--no-index`: only `features/125-gitignore-discipline.md:34,:80` (0 occurrences in requirements.md). `notes/`: in requirements only at SC-009:325; in detail only at :35.
- Closed wording: requirements:226 「包含且仅包含以下五项」, :268 「包含且仅包含该五项，不增不减」, detail:78 「包含且仅含五项（不增不减）」; `至少包含以下五项` appears only in CHK020:51.
- Creation-exit fix: `第四出口` at requirements:208; `显式授权` at requirements:208 only as 「无「显式授权」类创建出口」.
- Line counts: requirements.md 367 lines (`awk NR`); quality checklist 98; requirements checklist 40; feature detail 114.

**Anomalies**: 未发现异常
