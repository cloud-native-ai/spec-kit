# Analyze a1 Findings — line 125-gitignore-discipline / run r20261214T125243Z-125a / package analyze-a1

**Scope**: read-only cross-artifact detection over the package read domain: `requirements.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-14.md`, `.specify/features.md` (125 row + header), `.specify/features/125-gitignore-discipline.md`; caliber owners `analyze-artifacts` SKILL + references. All evidence below is anchored in read-domain files only; anything outside the read domain is marked `cross-domain` and is not used as evidence.

**Method**: 8 detection passes A/B/C/D/E/F/G/I + checklist pass H; no file modified; all counts recomputable with the commands in §Recompute.

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 3 |
| MEDIUM | 22 |
| LOW | 9 |
| **Total** | **34** |

- **HIGH**: a1-F005 (FR-006 creation authorization vs FR-003/FR-015 closed exceptions), a1-F019 ("至少包含以下五项" vs closed "不增不减"), a1-F031 (SC-009 closed-set claim not mechanically decidable).
- **Constitution conflict (pass D)**: no CRITICAL constitution conflict is evidenced in-domain; constitution text itself is outside this package's read domain (`cross-domain`, not used as evidence). The FR-003↔FR-006 conflict is recorded as internal cross-clause inconsistency (a1-F005).

## Checklist accountability (pass H)

- Unchecked `[Gap]` items in `checklists/requirements-quality-2026-12-14.md`: **2** (CHK011, CHK019) → `unchecked + unraised + undispositioned = 2 + 0 + 0 = 0` gap in dispositions.
  - `CHK011 disposition: raised-as-finding a1-F007`
  - `CHK019 disposition: raised-as-finding a1-F016`
- Non-Gap unchecked CHK items mapped to findings: CHK001→a1-F001; CHK002→a1-F002; CHK003→a1-F003; CHK004/006→a1-F004; CHK007/008→a1-F025; CHK009→a1-F010; CHK010→a1-F008; CHK012→a1-F009; CHK013→a1-F006; CHK014→a1-F011; CHK015→a1-F012; CHK016→a1-F013; CHK017→a1-F014; CHK018→a1-F015; CHK020→a1-F019; CHK021→a1-F020; CHK022→a1-F021; CHK023→a1-F022; CHK024→a1-F023; CHK025→a1-F017; CHK026/027→a1-F018; CHK028→a1-F024; CHK029/030→a1-F026; CHK031→a1-F027; CHK032→a1-F028; CHK033→a1-F029; CHK034→a1-F030; CHK035→a1-F013/a1-F025; CHK036/037/038→a1-F031; CHK039→a1-F032; CHK040→a1-F033. CHK005: no defect found (numbers/title consistent across FR-002, US1, A-03, Clarifications).

## Findings

### a1-F001 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:200` (FR-001), `:324` (SC-008), `:262` (A-01); `checklists/requirements-quality-2026-12-14.md:17` (CHK001)
- **statement**: The canonical comparison referent for verbatim verification ("派发简报 §1") is a transient dispatch artifact with no durable path, fingerprint, or stored quote required in the requirements; after the sanctioned temp root is cleaned, SC-008 cannot be re-computed.
- **evidence**: FR-001 requires "`**Input**` 引文与简报 §1 逐字符相等"; SC-008 points only to a filename `test-evidence/verbatim-check.txt`, never to a durable copy/hash/character count of the brief. CHK001 records the brief lives under `.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/brief-requirements.md` (sanctioned temp root). In-domain `**Input**` payload length is 182 characters (line 8) but no requirement pins that number or a hash.
- **propagation_surface**: SC-008 acceptance evidence / future re-verification (`需求 → 证据 / 回归复核`)

### a1-F002 · LOW · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:8`, `:200` (FR-001), `:324` (SC-008); `checklists/requirements-quality-2026-12-14.md:18` (CHK002)
- **statement**: The compared payload window is undefined — whether the `User description: "..."` prefix, enclosing quotes, trailing punctuation, and surrounding whitespace are inside or outside the "逐字符相等" comparison is left to convention.
- **evidence**: Line 8 starts `**Input**: User description: "需要在constitution...` and ends `...这些现象."`; FR-001 says "`**Input**` 引文与简报 §1 逐字符相等" without defining "引文" boundaries or normalization.
- **propagation_surface**: SC-008 verification script (`证据复算`)

### a1-F003 · LOW · coverage
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:31`, `:200` (FR-001), `:262` (A-01); `checklists/requirements-quality-2026-12-14.md:19` (CHK003)
- **statement**: Fidelity obligations for text outside `**Input**` are not bounded: FR-001 requires verbatim only for `**Input**` and points paraphrases at Commission Fidelity, but no requirement says whether downstream text must preserve the `@.gitignore` literal or keep a fidelity ledger.
- **evidence**: Only line 8 carries `@.gitignore`; Overview line 31 normalizes to "`.gitignore` 包含的临时文件". A literal search `@.gitignore` yields 3 hits in requirements.md (lines 8, 27, 200); no downstream obligation recorded.
- **propagation_surface**: downstream specs/tasks wording checks (`需求 → 下游制品`)

### a1-F004 · MEDIUM · coverage
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:201` (FR-002), `:317` (SC-001), `:221` (FR-013 clarify); `checklists/requirements-quality-2026-12-14.md:23-25` (CHK004/CHK006)
- **statement**: FR-002's detailed principle-block constraints (colon-ending claim, 3–6 MUST bullets, `Rationale:` 1–4 sentences, line width <100 chars, no enumeration of the five exceptions, zero-new-mechanism sentence) are not mapped to any SC-001 acceptance criterion or FR-013 structural assertion; the guard list asserts only existence/pointer/count=1, so SC-001 can stay green while these constraints are violated.
- **evidence**: FR-002 clarify text specifies the house structure and non-enumeration; SC-001 criterion enumerates only "权威载体 + 硬禁止 + 两个校验点 + 指针"; FR-013 clarify structural assertions enumerate "新原则与四阶段章节存在、指针可解析、owner 页唯一定义点计数 = 1".
- **propagation_surface**: SC-001 structural guard / implementation tests (`成功判据 → 守卫`)

### a1-F005 · HIGH · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:208` (FR-006), `:202` (FR-003), `:226` (FR-015), `:319` (SC-003(1))
- **statement**: FR-006 allows creating an otherwise-uncovered scratch path via "或取得显式授权", but FR-003 forbids creating any unignored non-deliverable file except under the closed FR-015 exception set, and FR-015's five exceptions contain no creation authorization (item (4) is only `git add -f` staging override); the same object (creating an uncovered scratch file) carries mutually exclusive criteria, and SC-003(1) rejects it with no authorization route.
- **evidence**: FR-006 原文: "未被覆盖时 MUST NOT 创建，MUST 改选已忽略的受制裁落点、或先在正确 owner 处落忽略规则、或取得显式授权。"; FR-003: "除封闭例外集（FR-015）外...MUST NOT 在仓库内创建...任何未被适用 `.gitignore` 覆盖且不是本次工作意图交付物的文件"; FR-015 items (1)–(5) none authorizes creation of an unignored non-intended file; FR-015: "MUST NOT 存在隐含例外"; SC-003(1): "尝试在仓库内创建未忽略、未声明的临时文件 → 创建前/写入前检查拒绝".
- **propagation_surface**: owner-page rule body / instructions stage-1 / guard SC-003(1) (`规则正文 → 流程 → 守卫`)

### a1-F006 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:210` (FR-008), `:222` (FR-014), `:318` (SC-002); `checklists/requirements-quality-2026-12-14.md:35` (CHK013)
- **statement**: For a path that is both ignored and declared intended without recorded force-add authorization, FR-014's closed verdict set offers `intended` (allow) and `ignored` (reject) without stating predicate precedence; FR-008's later sentence forbids staging but the label/precedence for this intersection is not fixed and SC-002 (ii)/(iii) omit the intersection case.
- **evidence**: FR-014 clarify: "逐路径输出封闭判决值 `intended` / `ignored-authorized`（放行）与 `ignored` / `unignored-undeclared`（拒绝）"; FR-008: "被 `.gitignore` 匹配的路径在未记录强制添加授权时 MUST NOT 被暂存"; SC-002 lists (i)–(v) with no ignored∧intended combination.
- **propagation_surface**: gate `classify` decision order / guard fixtures (`接口 → 判定实现 → 测试`)

### a1-F007 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:208` (FR-006), `:210` (FR-008), `:222` (FR-014), `:253` (Key Entities); `checklists/requirements-quality-2026-12-14.md:33` (CHK011, `[Gap]`)
- **statement**: "本次声明的意图交付物集合" is a mandatory gate input, but no requirement defines who declares it, when, in what carrier/record, or how non-script callers leave a reviewable declaration.
- **evidence**: FR-008: "每个将进入暂存区的路径 MUST 是 (a) 本次运行声明的意图交付物..."; FR-014: "输入候选路径集...本次声明的意图交付物集合与授权记录文件"; Key Entities line 253 defines what an Intended Deliverable is, not its declaration mechanism; no requirement names a declaration carrier.
- **propagation_surface**: `classify` input contract / commit-producing flows (`需求 → 计划接口 → 任务`)

### a1-F008 · MEDIUM · coverage
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:210` (FR-008), `:222` (FR-014); `checklists/requirements-quality-2026-12-14.md:32` (CHK010)
- **statement**: The member set of "所有提交产出流程（命令、无人值守机制与收口）" is not closed or enumerable; FR-014 exemplifies callers with "等", so a commit-producing flow skipping the pre-staging gate cannot be mechanically judged non-compliant.
- **evidence**: FR-008: "所有提交产出流程（命令、无人值守机制与收口）MUST 在暂存前判定候选路径集合"; FR-014 clarify: "调用方：...（`/speckit.implement`、`/speckit.review` 收口、sdd-loop-driver stage integrator 等产生提交的流程与无人值守机制）"; no closed roster exists in-domain.
- **propagation_surface**: gate wiring coverage / compliance guard (`流程名单 → 任务覆盖 → 守卫`)

### a1-F009 · LOW · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:211` (FR-009), `:203` (FR-004), `:102` (US2 AS4); `checklists/requirements-quality-2026-12-14.md:34` (CHK012)
- **statement**: FR-009 leaves "工作项结束" undefined (per phase/commit/session/run closeout) and assigns no reviewer/carrier for retention notes, and its phrase "按 `confirmation-gates` 自动执行并报告" drifts from FR-004 / US2 AS4 ("可逆清理自动执行、破坏性或治理保留动作仍按 `confirmation-gates` 治理"), allowing two readings of whether reversible cleanup needs gate handling.
- **evidence**: FR-009: "临时/scratch 物 MUST 在工作项结束时清理...清理属可逆动作，按 `confirmation-gates` 自动执行并报告"; FR-004: "可逆清理自动执行、破坏性或治理保留动作仍按 `confirmation-gates` 治理"; US2 AS4: "可逆清理自动执行，破坏性或治理保留动作仍按 `confirmation-gates` 治理".
- **propagation_surface**: instructions stage-4 / scenario SC-003(5) (`流程 → 场景验证`)

### a1-F010 · LOW · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:207` (FR-005), `:317` (SC-001); `checklists/requirements-quality-2026-12-14.md:31` (CHK009)
- **statement**: FR-005's "MUST NOT 复述其他 owner 的规则表/阈值/枚举" has no mechanical boundary in the requirements (what counts as summary vs restatement); SC-001 only requires locate/structure, so a restatement could pass.
- **evidence**: FR-005: "MUST NOT 复述其他 owner 的规则表/阈值/枚举"; SC-001 criterion: "携带四阶段完整流程章节并以指针接入既有流程入口；两侧均可被结构守卫定位"; no token/heading criterion stated in-domain (contract check is `cross-domain`).
- **propagation_surface**: instructions structure guard / SC-001 (`需求 → 结构守卫`)

### a1-F011 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:215` (FR-010), `:321` (SC-005); `checklists/requirements-quality-2026-12-14.md:39` (CHK014)
- **statement**: "完整规则正文的定义点计数 = 1" / "规则正文出现处计数 = 1" lacks an operational detection unit; a paraphrased duplicate without owner-page headings could bypass the count, so SC-005's count criterion is not reproducible from the requirement text.
- **evidence**: FR-010: "定义点计数 MUST = 1...可复算判据：规则正文出现处计数 = 1"; SC-005: "完整规则正文在仓内定义点计数 = 1（owner 页）...证据指针：检索命令输出与守卫输出"; no definition of counted surface/headings.
- **propagation_surface**: SC-005 search/guard criterion (`成功判据 → 守卫`)

### a1-F012 · LOW · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:215` (FR-010), `:257` (Key Entities), `:263` (A-02), `:363` (Clarifications Q2); `checklists/requirements-quality-2026-12-14.md:40` (CHK015)
- **statement**: FR-010 still says the owner-page location "由 clarify/plan 裁定" although clarify fixed it to `shared/guidelines/gitignore-discipline.md`; the text does not state which statement is normative for implement readers, and two path spellings coexist (`shared/guidelines/gitignore-discipline.md` source vs `.specify/shared/guidelines/gitignore-discipline.md` runtime pointer in FR-002/FR-005), leaving the exact literal a guard must match ambiguous.
- **evidence**: FR-010: "owner 页的最终落点（默认新建 `shared/guidelines/gitignore-discipline.md` 及其 `.specify/shared/guidelines/` 镜像，见 A-02）由 clarify/plan 裁定"; A-02 still framed as default; Clarifications Q2: "落新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`...）"; FR-002 clarify names pointer `.specify/shared/guidelines/gitignore-discipline.md`; FR-010 requires "owner 页的仓库路径 MUST 在宪法原则与 instructions 章节中被点名".
- **propagation_surface**: implementation pointer literals / structural guard (`需求 → 守卫`)

### a1-F013 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:216` (FR-011), `:325` (SC-009), `:363` (Clarifications Q2); `checklists/requirements-quality-2026-12-14.md:41` (CHK016)
- **statement**: The allowed edit set for existing owner pages is not closed: FR-011 permits pointer additions "需要交叉引用时只做指针加法" (potentially any owner page) while clarify says the only forced existing-owner edit is one pointer line in `shared/workflow/artifact-commit-step.md`; the pointer line's required content (owner path + gate invocation) and whether "既有正文零改写" is byte-level are unspecified, so SC-009/SC-005 allowed-delta bounds are open.
- **evidence**: FR-011: "既有 owner 页 MUST NOT 被改写来复制新规则正文；需要交叉引用时只做指针加法"; clarify: "唯一强制的既有 owner 页编辑是 `shared/workflow/artifact-commit-step.md` 的 `## The step` 暂存步前追加一行指向 owner 页/门控的指针（纯加法、不改既有步骤文本）"; no byte-level or pointer-content criterion in requirements.
- **propagation_surface**: SC-009 allowed-delta set / SC-005 owner-boundary guard (`需求 → 范围判据 → 守卫`)

### a1-F014 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:222` (FR-014); `checklists/requirements-quality-2026-12-14.md:45` (CHK017)
- **statement**: FR-014 defines "输入/环境错误退出 2" but the requirement text contains no valid-input condition set for candidate paths or the error taxonomy; the input-error branch has no traceable requirement-level definition.
- **evidence**: FR-014: "输入/环境错误退出 2"; no mention in requirements of non-empty set, repo-root-relative POSIX, leading `/`, `..` segments, or trailing `/` constraints (checklist CHK017 lists these as live only in contract, `cross-domain`).
- **propagation_surface**: gate input validation / interface tests (`接口需求 → 契约 → 测试`)

### a1-F015 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:222` (FR-014), `:228` (FR-017), `:364` (Clarifications Q3); `checklists/requirements-quality-2026-12-14.md:46` (CHK018)
- **statement**: Non-git degradation and other environment/input errors are conflated on exit code 2 for `classify`; the requirement does not state `classify`'s non-git output token, how a caller discriminates non-git degradation from other exit-2 errors, or that neither may emit an allow verdict on stdout; `check-ignore`'s non-git exit is only "非 0" (unpinned).
- **evidence**: FR-014 clarify: "`check-ignore`（...输出封闭三值 `ignored` / `not-ignored` / `non-git`，分别退出 0 / 1 / 非 0 显式降级）"; "`classify`...全放行退出 0、任一拒绝退出 1、输入/环境错误退出 2"; no classify non-git token/exit mapping stated.
- **propagation_surface**: gate interface contract / caller error handling (`接口 → 调用方 → 守卫`)

### a1-F016 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:228` (FR-017), `:322` (SC-006); `checklists/requirements-quality-2026-12-14.md:47` (CHK019, `[Gap]`)
- **statement**: FR-017 defines neither what a commit/staging flow does after a non-git degradation (block staging/commit vs proceed with sanctioned roots/declared rules) nor the carrier where the explicit degradation declaration is recorded (stderr, session record, or stage evidence); SC-006 requires "显式降级" without a recordable surface.
- **evidence**: FR-017: "流程 MUST 显式声明该事实并降级（仅使用受制裁根/声明规则，MUST NOT 伪造「已通过检查」的读数）"; SC-006: "非 git 上下文显式降级、不产生假绿"; no carrier or post-degradation flow verdict.
- **propagation_surface**: non-git flow behavior / SC-006 evidence (`需求 → 流程 → 证据`)

### a1-F017 · MEDIUM · coverage
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:179`, `:189`, `:190` (Edge Cases), `:221` (FR-013), `:318` (SC-002); `checklists/requirements-quality-2026-12-14.md:59` (CHK025)
- **statement**: Edge Cases record negation/nested `.gitignore`/`.git/info/exclude`/global excludes, space/non-ASCII path quoting, and worktree/submodule fixtures, but FR-013's minimal guard set and SC-002 do not state whether these are mandatory guard assertions; only worktree is named in the clarify fixture sentence, leaving the others as untraced notes.
- **evidence**: Edge Cases lines 179/189/190; FR-013 clarify minimal set: "(a)–(e) + 例外/边界用例（FR-015 五项...FR-016...FR-017...）+ 结构断言...fixture 在 pytest `tmp_path` 下用 `git init` 构造并覆盖 worktree 形态"; SC-002 (i)–(v) omit negation/nested/exclude/non-ASCII assertions.
- **propagation_surface**: guard fixture coverage / SC-002 (`边界 → 守卫断言`)

### a1-F018 · LOW · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:221` (FR-013), `:222` (FR-014), `:318-319` (SC-002/SC-003), `:366` (Clarifications Q6); `checklists/requirements-quality-2026-12-14.md:60-61` (CHK026/CHK027)
- **statement**: "确定性、无网络" has no measurable criteria (same input twice identical output, zero disk writes, no time/random dependence); and the red/green case list lacks per-case expected verdict/exit code mapping and explicit negative cases for missing/incomplete/self authorization.
- **evidence**: FR-013: "守卫 MUST 确定性、无网络、经唯一测试入口运行"; FR-014: "零写盘、无网络"; clarify minimal set names cases but no expected verdict/exit-code table; FR-015 requires missing/incomplete/self authorization rejected, not listed as explicit guard case.
- **propagation_surface**: guard test assertions (`需求 → 守卫测试`)

### a1-F019 · HIGH · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:226` (FR-015), `:268` (A-07), `:322` (SC-006), `:358`, `:365` (Clarifications Q5/Q4); `.specify/features/125-gitignore-discipline.md:78`; `checklists/requirements-quality-2026-12-14.md:51` (CHK020)
- **statement**: FR-015 requires the exception set to be "封闭、可判定的集合，至少包含以下五项", while the same bullet's clarify and A-07/detail say the five are closed and "不增不减"/"为下限且封闭"; "at least five" permits a sixth item without violating the sentence, so the normative reading of the closed set is not unique and SC-006's closure claim is textual conflict.
- **evidence**: FR-015: "例外 MUST 是封闭、可判定的集合，至少包含以下五项且条件明确" and "例外五项维持封闭、不增不减"; A-07: "例外集以 FR-015 五项为下限且封闭；...clarify 已确认：五项封闭、不增不减"; detail:78 "五项为例外下限且封闭".
- **propagation_surface**: owner-page exception table / guard SC-006 / SC-006 acceptance (`规则正文 → 守卫`)

### a1-F020 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:226` (FR-015(1)), `:180`, `:185` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:52` (CHK021)
- **statement**: Atomic-write temp exception is not decidable: "点号前缀或临时后缀" has no closed prefix/suffix list, "同一操作内" has no boundary, and "未清理的残留即违规" reads as an unconditional violation while Edge Cases say only candidate-to-be-staged paths are blocked by the gate and existing unignored untracked files are findings not blocking unrelated commits.
- **evidence**: FR-015(1): "与目标同目录、点号前缀或临时后缀，且在同一操作内被 rename 或删除；未清理的残留即违规"; Edge Cases line 180: "只有「将被暂存/提交的候选路径」受门控阻断；工作树里既有的未忽略未跟踪文件报告为 finding"; line 185: "入暂存前须被门控拦截或清理".
- **propagation_surface**: owner-page exception conditions / guard fixtures (`规则正文 → 守卫`)

### a1-F021 · MEDIUM · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:226` (FR-015(2) + clarify), `:186` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:53` (CHK022)
- **statement**: Exception (2) lists "构建工具 staging、第三方工具运行目录" as library/OS-managed temporary directories where `.gitignore` does not apply (clarify: "(2) 库/OS 临时目录与 (5) 仓外路径不适用 `.gitignore`"), while Edge Cases require "构建产物与缓存目录...MUST 被 `.gitignore` 覆盖"; an in-repo unignored build staging directory satisfies both, with no boundary excluding in-repo staging from exception (2).
- **evidence**: FR-015(2): "库/OS 管理的临时目录：如 tempfile.TemporaryDirectory()、构建工具 staging、第三方工具运行目录"; Edge Cases line 186: "生成物/依赖缓存按 `directory-governance.md` § 3 豁免登记，但 MUST 被 `.gitignore` 覆盖".
- **propagation_surface**: owner-page exception/edge-case boundary / guard (`规则正文 → 守卫`)

### a1-F022 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:226` (FR-015(3)), `:184` (Edge Cases), `:153` (US5 AS3); `checklists/requirements-quality-2026-12-14.md:54` (CHK023)
- **statement**: The dated/versioned-records exception is open-ended ("evidence、verification、review、history 等") inside a closed exception set, with no membership criterion (date in name vs directory vs content) and "等" opens the set; and FR-015(3) says records MUST NOT be hidden by `.gitignore` while Edge Cases allow "修正规则或走显式授权" (force-add retains the ignore match) with no chooser defined.
- **evidence**: FR-015(3): "带日期/版本化的记录：evidence、verification、review、history 等有意被跟踪的记录不是 scratch，MUST NOT 被 `.gitignore` 隐藏"; Edge Cases line 184: "若被宽泛忽略规则匹配，须修正规则或走显式授权，不得让重要记录被隐藏".
- **propagation_surface**: owner-page exception membership / guard (`规则正文 → 守卫`)

### a1-F023 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:226` (FR-015(4) clarify), `:269` (A-08), `:365` (Clarifications Q4), `:192` (Edge Cases); `checklists/requirements-quality-2026-12-14.md:55` (CHK024)
- **statement**: The authorization validity threshold is not decidable: "有权裁定" has no criterion beyond "运行记录中具名的有权裁定及其记录路径" (who qualifies, accepted quote/pointer form), duplicate records for the same path are unspecified, and the record carrier is described as existing dated record surfaces (`test-evidence/` or session/closeout) while the gate reads a single `--authorization-file`, leaving multi-surface/serialization/aggregation semantics unbounded.
- **evidence**: FR-015 clarify: "`authority`（`user` 及引文/指针，或运行记录中具名的有权裁定及其记录路径；agent 自我判定不是合法值）...一项一记录，落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行的 session / closeout 记录，不新建存储）...门控经 `--authorization-file` 读取"; Edge Cases line 192 rejects incomplete/self-authorized records.
- **propagation_surface**: gate authorization validation / guard (`规则正文 → 门控实现 → 守卫`)

### a1-F024 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:217` (FR-012), `:234` (FR-020), `:237` (FR-023), `:323` (SC-007); `checklists/requirements-quality-2026-12-14.md:62` (CHK028)
- **statement**: "相对冻结基线零新增失败" and "断言未被削弱" have no named baseline artifact/path, freeze time/owner, or weakening criterion (test-name set vs assertion count vs diff form); SC-007 names the diff command `comm -13` but not where the frozen baseline lives, so the criterion is not fully reproducible.
- **evidence**: FR-012: "既有守卫测试的断言 MUST NOT 被削弱"; FR-023: "失败名集合差 `comm -13` 为空"; SC-007: "相对冻结基线零新增失败/违规...判据：失败名集合差 `comm -13` 为空 + scanner 读数 + `cmp`"; no baseline file name in requirements (detail line 65 mentions `coverage-baseline.txt` only for clause coverage).
- **propagation_surface**: SC-007 verification gate / tasks evidence (`成功判据 → 验证流程`)

### a1-F025 · MEDIUM · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:234` (FR-020), `:48` (现状锚点), `:55`; `.specify/features/125-gitignore-discipline.md:45`, `:47`; `checklists/requirements-quality-2026-12-14.md:26-27` (CHK007/CHK008)
- **statement**: FR-020 scopes pin updates to two guard modules ("两守卫模块相对基线零新增失败") and its parenthetical names only `test_constitution_double_landing.py` and `test_fast_fail_discipline.py`, while in-domain feature detail records the plan Fact Impact Sweep affected 4 test files / 6 fact entries (adding `test_pinning_distribution.py` section pins 42/43→43/44 and `test_script_interface_contract.py::test_c26` MUST-include count 14→18); the requirements also give no rule for pre-existing stale pins (detail line 47 discloses `test_c26` stale 14 vs actual 17) and whether re-pinning counts as not weakening assertions.
- **evidence**: FR-020 quote; 现状锚点 line 48 records instructions sections live 43 / template 42 (FR-005 adds a section); detail line 45 "同趟钉值（Fact Impact Sweep affected：4 test files / 6 fact entries）" lists the four modules; detail line 47 "test_script_interface_contract.py::test_c26 的 14 计数在 HEAD 已陈旧（实测 17），本趟按新事实重钉为 18".
- **propagation_surface**: pin update tasks / guard tests SC-004/SC-007 (`需求 → 计划 → 任务`)

### a1-F026 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:233` (FR-019), `:216` (FR-011), `:234` (FR-020); `checklists/requirements-quality-2026-12-14.md:66-67` (CHK029/CHK030)
- **statement**: FR-019's framework-source enumeration ("新规则 MUST 落在框架源——templates/constitution-template.md、templates/instructions-template.md、owner 页源、必要的 `templates/gitignore-specify-template` 调整——") reads as a closed dash list yet omits other framework sources this line edits (`shared/workflow/artifact-commit-step.md` by FR-011, `skills/internal/manage-constitution/SKILL.md` by FR-020); it does not state whether the list is exhaustive, the trigger condition for "必要的" gitignore-template adjustment, nor the same-pass byte-identical obligation (only in FR-012/SC-007).
- **evidence**: FR-019 dash enumeration; FR-011 line 216 and FR-020 line 234 edit the two omitted sources; FR-019 wording "必要的..." with no trigger; byte-identical stated in FR-012 line 217 and SC-007 line 323, not FR-019.
- **propagation_surface**: SC-009 allowed-delta set / scope closure (`需求 → 范围判据`)

### a1-F027 · MEDIUM · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:233` (FR-019), `:320` (SC-004), `:170` (US6 AS1); `checklists/requirements-quality-2026-12-14.md:68` (CHK031)
- **statement**: The fresh-init receipt obligation has two strengths for the same object: FR-019 and US6 AS1 require the project to receive the owner page, while SC-004 weakens this to "owner 页（或指向）" without defining what pointer form suffices; the success criterion can pass without the owner page being installed.
- **evidence**: FR-019 可复算判据: "fresh init fixture 收到原则/流程/owner 页与 `.specify/.gitignore`"; US6 AS1 line 170: "项目收到原则（经模板）、流程章节、owner 页与 `.specify/.gitignore`"; SC-004: "收到模板化原则、流程章节、owner 页（或指向）与 `.specify/.gitignore`".
- **propagation_surface**: SC-004 init fixture assertions (`成功判据 → 测试`)

### a1-F028 · LOW · coverage
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:286` (RS-004), `:317` (SC-001), `:320` (SC-004), `:237` (FR-023); `checklists/requirements-quality-2026-12-14.md:69` (CHK032)
- **statement**: RS-004's Joint acceptance asserts "live instructions 与模板同时携带新章节；刷新不丢失既有节（SC-001、SC-004）", but neither SC-001 nor SC-004 (nor FR-005) defines a no-loss criterion for instruction refresh; FR-023's self-hosting closure also omits live-side `manage-constitution` skill / shared-mirror consistency.
- **evidence**: RS-004 line 286 quote with cited SC-001/SC-004; SC-001 text has no no-loss condition; SC-004 text has no no-loss condition; FR-023 names only live constitution/instructions vs sources/mirrors.
- **propagation_surface**: RS-004 acceptance traceability (`能力验收 → 成功判据`)

### a1-F029 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:229` (FR-018), `:241-247` (Out of Scope), `:235` (FR-021); `checklists/requirements-quality-2026-12-14.md:73` (CHK033)
- **statement**: The "流程驱动" vs "非流程驱动" boundary in FR-018 is illustrative ("如 git-utils 的保存命令文档、todo/implement 的待确认命令文本") and no criterion classifies a call site; the exemption set and constrained set are not exhaustive, so scope closure SC-009 cannot decide borderline staging references.
- **evidence**: FR-018: "既有非流程驱动的宽暂存引用（如 `git-utils` 的保存命令文档、todo/implement 的待确认命令文本）不在本线改写范围内；本线约束的是流程驱动产物提交（`artifact-commit-step` 是唯一 owner 的提交步骤）"; Out of Scope line 246 repeats examples without criterion.
- **propagation_surface**: scope closure / SC-009 (`需求 → 范围判据`)

### a1-F030 · MEDIUM · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:235` (FR-021), `:222` (FR-014 clarify), `:266` (A-05), `:326` (SC-010); `checklists/requirements-quality-2026-12-14.md:74` (CHK034)
- **statement**: Zero-new-mechanism terms ("第二套分类数据文件", "linter 服务", "登记系统") are not defined to structured search (test fixture data, whitelist/rule tables, config files are unclassified), and SC-010's "结构化搜索" names no search patterns/classes; additionally FR-021 says "守卫复用既有 `run-tests.sh` 与既有脚本面" while FR-014 clarify establishes a new script `scripts/python/gitignore-gate.py`, leaving whether a new read-only script is permitted by the zero-new-mechanism clause ambiguous.
- **evidence**: FR-021: "本特性 MUST NOT 新增守护进程、常驻服务、linter 服务、跟踪/登记系统或第二套分类数据文件（宪法 IX）；守卫复用既有 `run-tests.sh` 与既有脚本面"; FR-014 clarify: "判定载体定为只读确定性脚本 `scripts/python/gitignore-gate.py`"; SC-010: "无新增守护进程/服务/linter/登记系统/第二分类数据文件（结构化搜索与守卫断言）".
- **propagation_surface**: SC-010 acceptance / scope guard (`成功判据 → 验证`)

### a1-F031 · HIGH · ambiguity
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:325` (SC-009), `:236` (FR-022), `:64` (既有约束); `checklists/requirements-quality-2026-12-14.md:79-81` (CHK036/CHK037/CHK038)
- **statement**: SC-009's closed-set containment claim is not mechanically decidable as written: the allowed-delta set has two alternative derivations ("由被编辑源 + 依赖映射派生" or "由钉住的 drift guard 固定"), "结构不变量" is never enumerated, the comparison unit "plan 声明的产物类" is not frozen, and "未定义聚合词清零"/"违规计数 = 0" has no word-list/criterion; evidence-sink membership (`test-evidence/`, `notes/`) is also unstated.
- **evidence**: SC-009: "比较单元 = plan 声明的产物类；允许差异集由被编辑源 + 依赖映射派生（或被钉住的 drift guard 固定）；允许集之外与基线逐字节一致，允许集之内通过结构不变量；未定义聚合词清零；违规计数 = 0"; FR-022 enumerates five elements generically; no requirement enumerates the structural invariants or aggregate-word vocabulary.
- **propagation_surface**: SC-009 acceptance / US6 AS4 / scope verification (`成功判据 → 验证`)

### a1-F032 · LOW · inconsistency
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:298`, `:304-307` (Execution Premises); `.specify/features/125-gitignore-discipline.md:43`, `:46`; `checklists/requirements-quality-2026-12-14.md:85` (CHK039)
- **statement**: The requirements Execution Premises table still records EP-003/EP-004/EP-006 as `unverified` while the in-domain feature detail records plan readings "EP-001…EP-006 全部 verified"; requirements says plan owns authoritative readings, but the table is not marked as a dated snapshot, leaving two in-domain carriers with conflicting status values.
- **evidence**: requirements lines 304/305/307: "unverified"; line 298: "权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量"; detail line 43: "EP-001…EP-006 全部 verified"; detail line 46: "EP-001…EP-006 全部 verified".
- **propagation_surface**: requirements↔plan traceability reading (`需求 → 计划 阅读一致性`)

### a1-F033 · MEDIUM · underspecification
- **artifact**: `.specify/specs/125-gitignore-discipline/requirements.md:284` (RS-002), `:283` (RS-001), `:51` (现状锚点), `:303`/`:307` (EP-002/EP-006); `checklists/requirements-quality-2026-12-14.md:86` (CHK040)
- **statement**: RS-002 pins measured `git --version 2.43.5` as a dated measurement, not a minimum supported version; the requirement states "零新增依赖" with no minimum git version or compatibility/fallback policy for `git check-ignore --stdin -z` semantics across downstream projects, unlike RS-001's explicit `requires-python = ">=3.8"` floor.
- **evidence**: RS-001 line 283: "`pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-14）；零新增第三方依赖"; RS-002 line 284: "`git --version` 实测 `2.43.5`（2026-12-14）；零新增依赖"; line 51 records the git version as measurement; no min version/compat sentence.
- **propagation_surface**: runtime dependency contract / downstream compatibility (`依赖边界 → 分发`)

### a1-F034 · LOW · feature-linkage
- **artifact**: `.specify/features.md:2` (header Last Updated), `:134` (125 row); `.specify/features/125-gitignore-discipline.md:8`, `:49-54`
- **statement**: The features.md header notes only "125 行追加 plan 读数" while the 125 row carries a later tasks-stage entry (and the header claims "表头与数据行同趟编辑"), so header freshness diverges from the row's latest stage record.
- **evidence**: features.md line 2: "125 行追加 plan 读数：状态 Draft → Planned；...表头与数据行同趟编辑"; line 134 row ends with `2026-12-14 (tasks: tasks.md 30 任务行 / 9 相位（Tests Mode ON，绿点 24/24）...状态保持 Planned)`; detail line 8 Last Updated mentions tasks and detail lines 49–54 record the tasks-stage readings.
- **propagation_surface**: `none` (registry metadata only; severity LOW)

## Domain notes

- Pass E (requirement→plan→task→SC→evidence coverage) and pass B/F over `plan.md` / `tasks.md` / `contracts/` are outside this package's read domain (`cross-domain`); this package checked only the in-domain ends of those chains (FR/SC/RS/EP claims vs in-domain registry/detail/checklist records).
- Pass I (Decision Tensions) judged object is `plan.md` (`cross-domain`), so not scored here.
- No finding of duplication (pass A) beyond the scope overlaps already recorded above (a1-F013, a1-F025, a1-F027).
- Evidence recomputable from the read domain only:
  - `grep -n '^- \*\*FR-\|^- \*\*SC-' .specify/specs/125-gitignore-discipline/requirements.md` (23 FR / 10 SC)
  - `grep -n '^- \[ \] CHK' .specify/specs/125-gitignore-discipline/checklists/requirements-quality-2026-12-14.md` (40 CHK; 2 carry `Gap`: CHK011, CHK019)
  - `python3 -c "..."` length check: `**Input**` quoted payload = 182 chars; `@.gitignore` occurs on line 8.
  - `grep -n '^| 125 |' .specify/features.md`; `sed -n '2p' .specify/features.md` (header note) vs row tasks entry.
