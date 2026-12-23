# analyze-r2-a1 findings — 132-pinning-audit

- line: `132-pinning-audit`
- run: `r20261218T024023Z-132a`
- package: `analyze-r2-a1`
- executor_id: `132-pinning-audit-analyze-r2-a1`
- round: 2 (full re-run after repair-r1 `010780aed`; independent detection — round-1 findings files were not read; judgment basis restricted to the read domain below)
- read domain:
  - `.specify/specs/132-pinning-audit/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`
  - `.specify/features.md`
  - `.specify/features/132-pinning-audit.md`
  - `.specify/features/120-pinning-methodology.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/r2-a1-findings.md`
- severity counts: CRITICAL 0 · HIGH 0 · MEDIUM 7 · LOW 7
- anomaly: 未发现异常

## Detection Summary

Passes run on the read domain: A (duplication), B (ambiguity), C (underspecification), E (in-domain coverage), F (inconsistency), G (feature relevance/linkage), H (checklist accountability), I (decision-tension records — judged object `plan.md` is outside this package's read domain, not adjudicated; cross-domain). D (constitution alignment) is not adjudicated: `.specify/constitution.md` is outside this package's read domain (cross-domain; no constitution-based finding raised).

Deterministic readings (read-only):
- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → `status: ok`, `0 error(s), 0 warning(s)`, `scanned: 369 lines, 30 definition rows, 8 shared strings` (id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker / assumptions-required all pass), rc 0.
- `validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → `status: ok`, 0 error / 0 warning, `lines: 99, items: 40, traceable: 40, traceability_ratio: 1.0`, rc 0.
- `pre-analyze-check.py --repo . --spec-dir .specify/specs/132-pinning-audit --stage requirements` → `decision: pass`, errors 0, advisories 129, waived 0 (`fr: 20, sc: 10, tasks: 48, clauses: 33, files: 13`), rc 0; one advisory is `missing-path` at `checklists/requirements-quality-2026-12-18.md:17` for `.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`.
- Structural counts read in-domain: FR 20 (20/20 带「可复算判据」), SC 10 (10/10 带「承载」), User Stories 6, Acceptance Scenarios 21, Edge Cases 15, Assumptions A-01…A-16 (16), Runtime Stack RS-001…RS-012 (12), Execution Premises EP-001…EP-007 (7), Shared Strings STR-001…STR-008 (8); `.specify/features.md` has 124 feature rows with 124 unique IDs (`**Total Features**: 124`), row 132 Status `Planned`, row 120 Status `Ready for Review`.
- Pass A (duplication): no standalone duplication finding; the FR / Acceptance-Scenario / Edge-Case / Key-Entity restatements are the template's structural cross-references, not drifting duplicate carriers.
- Pass E (in-domain coverage): every FR carries a 「可复算判据」 and is referenced by at least one acceptance scenario or SC; every SC names its 承载 FR(s); task-level coverage is not adjudicated here (`tasks.md` is outside the read domain).
- Pass H (checklist accountability): see `## Checklist Accountability` — 6 unchecked `[Gap]` items, 5 raised as findings, 1 dispositioned covered-by, 0 undispositioned.

## Findings

### r2-a1-F001 · MEDIUM · underspecification
- id: r2-a1-F001
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:80`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:249`, `.specify/specs/132-pinning-audit/requirements.md:313`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:27`
- statement: FR-009 names the JSON top-level key `exit_scope` but no clause in the read domain defines its value domain or its mapping to the process exit codes; SC-001 only requires the payload to satisfy FR-009's keys and sections.
- evidence: requirements.md:202 「JSON 载荷顶层键为 `workspace_root` / `families` / `scanned` / `declarations`（每条含 `path` / `line` / `site` / `kind` / `form`）/ `findings` / `budget`（`path` / `kind` / `reading`）/ `exceptions`（`identity` / `reason`）/ `unreadable`（`path` / `reason`）/ `not_observable` / `exit_scope`」 — no value domain follows; requirements.md:80 requires payload 「载荷含 … / `exit_scope`」; requirements.md:313 SC-001 「`--json` 载荷与文本输出满足 FR-009 的键与节」; requirements.md:249 Key Entities 「审计读数：JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）」. Related unchecked `[Gap]` checklist item: `checklists/requirements-quality-2026-12-18.md:27` CHK008 (「取值 `clean` / `findings` / `unreadable-carrier` 仅见于契约」).
- propagation_surface: plan.md / contracts / tasks.md / tests（cross-domain；是否已在契约层定义取值未裁决）

### r2-a1-F002 · MEDIUM · underspecification
- id: r2-a1-F002
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:175`, `.specify/specs/132-pinning-audit/requirements.md:199`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:44`
- statement: The `unreadable-carrier` finding is only specified with `path` and `reason`, while FR-009 requires every finding to carry `line` and `identity`; the read domain also leaves undefined what `line`/`identity` hold for an unreadable carrier, whether declarations targeting an unreadable target skip later judgments, and how repeated hits on the same unreadable path are de-duplicated.
- evidence: requirements.md:199 FR-006 「载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3——不可读绝不报告为零 finding，findings 仍完整打印，退出 3 优先于退出 1。」; requirements.md:175 Edge Case 「读取失败（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path 与 reason 可见）且退出码 3；…」; requirements.md:202 FR-009 「finding 形如 `{label, path, line, message, identity}`」. Related unchecked `[Gap]` checklist item: `checklists/requirements-quality-2026-12-18.md:44` CHK019.
- propagation_surface: plan.md / contracts / tasks.md / tests（cross-domain）

### r2-a1-F003 · MEDIUM · underspecification
- id: r2-a1-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/requirements.md:201`, `.specify/specs/132-pinning-audit/requirements.md:316`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:56`
- statement: FR-008 and SC-004 define budget readings only for the `skills` family, the `instruction` surface and the `shared` family; no clause in the read domain states what `budget` reading a `templates`-family inline carrier gets, leaving the family's budget behavior unclosed.
- evidence: requirements.md:201 FR-008 「仅 `form: inline` 的 pin 声明计入载体预算；`skills` 族载体调用既有 … `instruction` 面取声明行之前最近的 `## ` 节 … `shared` 族载体读数 `not-evaluable`」 — `templates` absent; requirements.md:179 Edge Case 「`skills` 族载体委派既有 `skill-shape.py` …；`instruction` 面 …；`shared` 族 → `not-evaluable`」 — `templates` absent; requirements.md:316 SC-004 names only 「`skills` 族 … `instruction` 面 … `shared` 族 `not-evaluable`」. Related unchecked `[Gap]` checklist item: `checklists/requirements-quality-2026-12-18.md:56` CHK025 (「data-model 与契约把它定为 `not-evaluable`」 — cross-domain, unverified here).
- propagation_surface: plan.md / data-model.md / contracts / tests（cross-domain）

### r2-a1-F004 · LOW · ambiguity
- id: r2-a1-F004
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:82`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:26`
- statement: The requirements state that exit-2 runs emit no reading (US1 AS3), but do not state which stream (stdout or stderr) carries the exit-2 diagnostic message, so the exit-2 output obligation is only partly decidable from requirement text alone.
- evidence: requirements.md:82 US1 AS3 「**Then** 退出 2 且不输出读数；`-h` / `--help` 零副作用应答，`--version` 单行身份，引擎不写任何文件（含字节码缓存）」; requirements.md:202 FR-009 「退出码 … / 2 用法或输入错误（未声明选项、缺失 workspace、缺失或不可用的声明事实） …」 — no stream specified. Related unchecked `[Gap]` checklist item: `checklists/requirements-quality-2026-12-18.md:26` CHK007 (its 「「退出 2 不输出读数」只在契约条款成文」 premise is already partly answered by requirements.md:82; the stream question remains).
- propagation_surface: contracts / tests（cross-domain）

### r2-a1-F005 · LOW · underspecification
- id: r2-a1-F005
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:219`, `.specify/specs/132-pinning-audit/requirements.md:318`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:71`
- statement: FR-017 and SC-006 require a fresh `specify init` fixture to receive the engine, four facts and updated docs/templates, but the read domain names no fixture identity (agent / platform / shell), temp root, copy entry, per-byte comparison manifest, or whether the `specify init` engine itself is a zero-change consumer.
- evidence: requirements.md:219 FR-017 「fresh `specify init` 项目 MUST 经既有资产复制收到引擎、四份事实、更新后的 owner 文档与命令副本。**可复算判据**：`--check` 读数、fresh-init fixture 产物清单与 framework-map 路径解析（SC-006）。」; requirements.md:318 SC-006 「fresh `specify init` fixture 收到引擎、四份事实与更新文档 / 模板（…判据：`--check` 读数 + fresh-init 产物清单 + 模板行定位…） **Path**: final」. Related unchecked `[Gap]` checklist item: `checklists/requirements-quality-2026-12-18.md:71` CHK034.
- propagation_surface: plan.md / quickstart.md / tasks.md（cross-domain）

### r2-a1-F006 · LOW · inconsistency
- id: r2-a1-F006
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:51`, `.specify/specs/132-pinning-audit/requirements.md:267`, `.specify/specs/132-pinning-audit/requirements.md:302`
- statement: The four fact files' line counts are recorded in two incompatible sequences: the per-file listing gives declaration-kinds 14 / forms 13 / finding-labels 22 / scan-surface 34, while A-15 and EP-006 write `14 / 22 / 13 / 34` against the document's canonical four-fact order (kinds, forms, finding-labels, scan-surface), transposing forms (13) and finding-labels (22).
- evidence: requirements.md:51 「`pinning-declaration-kinds.yaml` 14 行（…）；`pinning-forms.yaml` 13 行（…）；`pinning-finding-labels.yaml` 22 行（…）；`pinning-scan-surface.yaml` 34 行（…）」; requirements.md:267 A-15 「`pin-audit.py` 812 行、四份事实 14 / 22 / 13 / 34 行、…」; requirements.md:302 EP-006 「§ 现状锚点（812 行引擎；14 / 22 / 13 / 34 行事实；…）」; the canonical order is used at requirements.md:90 ([[STR-005]] / [[STR-006]] / [[STR-007]] / [[STR-004]]) and requirements.md:207 FR-011 (same four slugs in that order).
- propagation_surface: none

### r2-a1-F007 · MEDIUM · feature-linkage
- id: r2-a1-F007
- severity: MEDIUM
- category: feature-linkage
- artifact: `.specify/features/132-pinning-audit.md:15`, `.specify/features/132-pinning-audit.md:6`, `.specify/features/120-pinning-methodology.md:81`, `.specify/features.md:140`
- statement: After the plan-stage transition of Feature 132 to `Planned`, two live feature-metadata statements still describe Feature 132 as `Draft`: the Feature 132 detail Overview and the Feature 120 detail Related Specifications entry, conflicting with the same files' / registry's `Planned` status.
- evidence: `.specify/features/132-pinning-audit.md:15` 「… this spec extends Feature 120's existing pinning carrier family; Feature 132 stays a registered spec row (`Draft`) and Feature 120's status is held at `Ready for Review` (no regression). …」 vs `.specify/features/132-pinning-audit.md:6` 「**Status**: Planned」 and `.specify/features/132-pinning-audit.md:99` plan row 「… `Draft → Planned` …」; `.specify/features/120-pinning-methodology.md:81` Related Specifications 「演化规格（spec 行 132，`Draft`；2026-12-18 clarify 绑定）」 vs `.specify/features.md:140` row 132 Status cell `Planned`. (`.specify/features/120-pinning-methodology.md:23` is a dated clarify record and is not counted.)
- propagation_surface: none

### r2-a1-F008 · LOW · inconsistency
- id: r2-a1-F008
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:321`, `.specify/specs/132-pinning-audit/requirements.md:225`, `.specify/specs/132-pinning-audit/requirements.md:322`
- statement: SC-009's allowed-delta set explicitly enumerates the spec subtree and `.specify/features/120-pinning-methodology.md` but does not name the two feature-registry carriers that FR-020/SC-010 require this feature to edit (`.specify/features.md`, `.specify/features/132-pinning-audit.md`); their coverage rests solely on being named in `plan.md` § Expected Artifact Set (cross-domain, unverified in this read domain).
- evidence: requirements.md:321 SC-009 「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（…）∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下的全部文件（…）∪ `.specify/features/120-pinning-methodology.md`（clarify 绑定注记）；…」; requirements.md:225 FR-020 「… Feature 132 未绑定注册行（`.specify/features.md`，`**Total Features**` 与数据行同趟编辑）与详情文件 `.specify/features/132-pinning-audit.md` …」; requirements.md:322 SC-010 「…`.specify/features.md` 的 132 行与 `Total Features` 同趟更新、`.specify/features/132-pinning-audit.md`（Draft）在位；…」.
- propagation_surface: plan.md § Expected Artifact Set（cross-domain）

### r2-a1-F009 · LOW · inconsistency
- id: r2-a1-F009
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:208`, `.specify/specs/132-pinning-audit/requirements.md:314`, `.specify/specs/132-pinning-audit/requirements.md:90`, `.specify/specs/132-pinning-audit/requirements.md:98`, `.specify/specs/132-pinning-audit/requirements.md:247`, `.specify/specs/132-pinning-audit/requirements.md:260`
- statement: The scan-surface exclusions count is stated with conflicting quantifiers: FR-012 requires `exclusions` 「至少三项」 while Overview, US2 AS1, Key Entities, A-08 and SC-002 state 「3 条排除」.
- evidence: requirements.md:208 FR-012 「`exclusions` 至少三项（扫描源的机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录）」; requirements.md:314 SC-002 「[[STR-004]]（`rule` = [[STR-003]]、3 族、instruction 面、3 条排除、5 条 `non_observable`）」; requirements.md:90 「扫描面（3 个族、instruction 面、3 条排除、5 条不可观测面）」; requirements.md:98 「… 3 条排除、5 条 `non_observable`）」; requirements.md:247 「… 3 条排除、5 条不可观测面 …」; requirements.md:260 「… 3 条排除与 5 条 `non_observable` 保持 …」.
- propagation_surface: contracts / tests（cross-domain）

### r2-a1-F010 · MEDIUM · underspecification
- id: r2-a1-F010
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:171`, `.specify/specs/132-pinning-audit/requirements.md:172`, `.specify/specs/132-pinning-audit/requirements.md:173`, `.specify/specs/132-pinning-audit/requirements.md:198`, `.specify/specs/132-pinning-audit/requirements.md:200`
- statement: FR-005 merges all violations of a declaration block into one `invalid-declaration` finding, but no clause states whether an invalid declaration still participates in theme-identity grouping / emphasis rules (FR-007), locator resolution (FR-006) or budget counting (FR-008), so the finding set for mixed-invalid inputs is not fully determined by requirement text.
- evidence: requirements.md:171 「…逐项构成 `invalid-declaration` 的违规描述（同块合并为一条 finding，消息列出全部违规）…」; requirements.md:198 FR-005 「任何违规（含未闭合块、块内空白行、未知键、重复键、空值、缺必填键、键间约束）MUST 合并为一条 `invalid-declaration` finding（消息列出全部违规）；…否则同样记 `invalid-declaration`。」; requirements.md:200 FR-007 continues to group by 主题身份 / 逐字 `theme` without stating whether an `invalid-declaration` participates; requirements.md:172 Edge Case 「主 `site` 不在 `sites` 中 → `emphasis-incomplete`（FR-007），不计入键间约束违规。」 shows one exclusion but not the general participation rule.
- propagation_surface: plan.md / data-model.md / contracts / tests（cross-domain）

### r2-a1-F011 · MEDIUM · ambiguity
- id: r2-a1-F011
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:174`, `.specify/specs/132-pinning-audit/requirements.md:198`, `.specify/specs/132-pinning-audit/requirements.md:199`
- statement: FR-006 and the locator edge case define the `path#Heading` locator shape and require the heading to appear exactly once, but do not state the path base (repo root vs carrier file), whether heading matching is case- or whitespace-sensitive, how a heading text containing `#` splits, or whether headings inside fenced code blocks count toward the occurrence count.
- evidence: requirements.md:174 Edge Case 「**locator 形态**：`path#Heading` 缺 `#`、缺 path 或标题为空、目标文件不存在、标题在目标文本中出现次数 ≠ 1 → 不可解析；site 不可解析 → `stale-pin`，owner 不可解析 → `dangling-pointer`。」; requirements.md:199 FR-006 「locator 解析 MUST 采用 `path#Heading` 形态（path 与标题都非空）；目标文件必须存在且标题文本在目标文件中恰出现一次；…」; requirements.md:198 FR-005 adjacency requires 「声明所在载体路径等于 `site` 路径」 without defining the path base.
- propagation_surface: plan.md / data-model.md / contracts / tests（cross-domain）

### r2-a1-F012 · LOW · inconsistency
- id: r2-a1-F012
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:63`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:98`
- statement: The checklist's Notes「Open findings posture」still lists CHK029 (SC-005 / baseline-red conflict) and CHK038 (SC-009 allowed-set gap) among the open high-impact items, while the two items themselves carry repair-r1 annotations stating the conflict/gap is resolved.
- evidence: checklists/requirements-quality-2026-12-18.md:63 CHK029 「…（repair-r1：已一致，冲突消除） [Conflict, Consistency, FR-019, SC-005, SC-007]」; :81 CHK038 「…（repair-r1：SC-009 已显式命名上述路径） [Gap, Completeness, FR-002, SC-009]」; :98 Notes 「**Open findings posture**: 高影响条目集中在 … SC-005「既有 pinning 守卫绿」与基线红项冲突（CHK029）、… SC-009 允许集缺 checklist / checkpoints 等产物类（CHK038）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。」
- propagation_surface: none

### r2-a1-F013 · MEDIUM · underspecification
- id: r2-a1-F013
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:191`, `.specify/specs/132-pinning-audit/requirements.md:320`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:17`
- statement: FR-001/SC-008 anchor the verbatim comparison to dispatch brief §1.1, which the checklist locates at the ephemeral temp path `.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`; that path is absent from the worktree and requirements declare no persistent copy or fingerprint (hash / character count) of the canonical source, so SC-008 is not independently re-verifiable from the read domain.
- evidence: requirements.md:191 FR-001 「本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1.1 的委托原文 … **可复算判据**：`**Input**` 引号内文本是简报 §1.1 原文字符串的逐字符子串（SC-008）。」; requirements.md:320 SC-008 「… 比对记录落 `test-evidence/verbatim-check.txt` …」; checklists/requirements-quality-2026-12-18.md:17 CHK001 「… 该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？」; `pre-analyze-check.py --stage requirements` emits advisory `missing-path` for that path at `checklists/requirements-quality-2026-12-18.md` line 17; `ls` of the worktree path returns `No such file or directory`.
- propagation_surface: none

### r2-a1-F014 · LOW · feature-linkage
- id: r2-a1-F014
- severity: LOW
- category: feature-linkage
- artifact: `.specify/features/132-pinning-audit.md:88`, `.specify/features/132-pinning-audit.md:42`
- statement: The Feature 132 detail's Related Files evidence list omits existing clarify-stage and repair-r1 evidence files that the same file cites or that are present under `test-evidence/`.
- evidence: `.specify/features/132-pinning-audit.md:88` 「- Evidence: .specify/specs/132-pinning-audit/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / measurements-2026-12-18.txt / requirements.jsonl；plan-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl；tasks-gates.txt / tasks.jsonl；checklist-gates.txt / checklist-validator-requirements-quality-2026-12-18.json / checklist-spec-readings.txt / checklist-selfcheck.txt / checklist.jsonl）」; `.specify/features/132-pinning-audit.md:42` cites 「证据 `test-evidence/clarify-facts.txt` / `clarify-gates.txt`」; `test-evidence/` also contains `clarify.jsonl`, `repair-r1-gates.txt`, `repair-r1.md` (none listed at :88).
- propagation_surface: none

## Checklist Accountability

Unchecked `[Gap]` items under `.specify/specs/132-pinning-audit/checklists/` (H pass):

- CHK007 disposition: raised-as-finding r2-a1-F004
- CHK008 disposition: raised-as-finding r2-a1-F001
- CHK019 disposition: raised-as-finding r2-a1-F002
- CHK025 disposition: raised-as-finding r2-a1-F003
- CHK034 disposition: raised-as-finding r2-a1-F005
- CHK038 disposition: covered-by requirements.md § SC-009 (line 321; repair-r1 annotation at checklists/requirements-quality-2026-12-18.md:81)

Count: unchecked `[Gap]` items = 6; raised-as-finding = 5; covered-by = 1; undispositioned = 0; `unchecked + unraised + undispositioned = 0` (the 6 `[Gap]`-tagged items are 0 + 0 + 0). The remaining 34 unchecked CHK items carry no `[Gap]` tag and remain open review questions in the dated checklist (outside the `[Gap]` gate rule); `checklists/requirements.md` has no unchecked items.

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 7 | r2-a1-F001, r2-a1-F002, r2-a1-F003, r2-a1-F007, r2-a1-F010, r2-a1-F011, r2-a1-F013 |
| LOW | 7 | r2-a1-F004, r2-a1-F005, r2-a1-F006, r2-a1-F008, r2-a1-F009, r2-a1-F012, r2-a1-F014 |

未发现 CRITICAL/HIGH。

- anomaly: 未发现异常
