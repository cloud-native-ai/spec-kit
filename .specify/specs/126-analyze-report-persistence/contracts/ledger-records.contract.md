# Contract: ledger 记录、stable ID、disposition 与跨轮次一致（ledger-records）

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**FR 覆盖**: FR-006, FR-007, FR-008, FR-009, FR-010, FR-011
**载体**: `<spec-dir>/analyze-reports/round-<NN>/findings.jsonl` 与 `round.json`（完整字段 schema 归 owner 文档 `shared/definitions/analyze-report-definitions.md`）

本契约固定 finding 记录最小字段、stable ID 形态、disposition 封闭词表、residue 规则、跨轮次沿用与 rerun delta 派生、round record 字段与保留。

## 条款

- **C-07** (stable finding ID): ledger 中每条 finding 的 `id` MUST 匹配 `^[A-Z]-\d{2}$`（单个大写类别首字母 + 两位零填充序号，如 `C-01`、`H-02`、`I-01`），不带 scope 字母前缀或 scope 编号；同一 ledger 内 ID MUST 唯一；跨轮次全局唯一；一旦分配给某 finding MUST NOT 复用给另一 finding、MUST NOT 重编号；新 finding MUST 取该前缀下未被占用的新序号；两个不同问题试图复用同一 ID 判校验失败（dup-id），绝不覆盖旧行；既有 ID 的前缀与两位序号约定见 `research.md` M-08（1020/1020 既有报告表格行匹配）。(FR-006)
- **C-08** (finding record minimal required fields): 每条 `findings.jsonl` 行的 JSON 对象 MUST 至少携带：`id`、`category`、`severity`（封闭集 `CRITICAL`/`HIGH`/`MEDIUM`/`LOW`）、`claim`、`locations`（至少一处，C-09 文法）、`evidence`、`disposition`（C-10 封闭词表）、`status`（封闭集 `new`/`carried`/`residue`，表示本轮来源）与 `round`（整数轮次号）；条件字段：`reason`（`deferred`/`rejected` 与全部 residue row MUST 非空）与 C/H 验证字段（经独立验证的 CRITICAL/HIGH MUST 保留 `confirm`/`downgrade`/`reject` 结论、依据与 `evidence_supported` / `evidence_not_supported` 证据边界）；字段完整形态由 owner 文档拥有。(FR-007)
- **C-09** (locations / locus grammar): 每条 finding 的每个位置 MUST 以 `<repo-relative-path>:<1-based-line>` 记录（仓库根相对路径 + 冒号 + 1 起始行号；路径不含换行，按最后一个冒号切分）；`locations` MUST 至少一处；每处 locus MUST 可被确定性工具解析并与当前文件内容对照（路径或行不存在即由检查器判定）。文法无效的 locus（按最后一个冒号切分畸形、路径为空、行号非十进制数字或非正行号 [≤0]）判 `invalid`；文法合法但文件缺失、行号越界或行文本变更判 `stale`。(FR-007, FR-011)
- **C-10** (disposition closed set and required reason): 每条 finding 行 MUST 携带 `disposition`，取值 MUST 来自封闭词表 `open` / `fixed` / `deferred` / `rejected`；`deferred` 与 `rejected` MUST 携带非空 `reason`；`fixed` MUST 携带经 C-18 核对的 digest 条目（声明 `fixed` ≠ 计入 fixed/Resolved：C-11/C-18 的无权威轮且无条目 [`missing-digest`] 等例外分支不构成 fixed、不计 Resolved、不关闭门禁）；词表增删 MUST 修订 owner 文档。(FR-008)
- **C-11** (cross-round ID continuity): 第 N+1 轮 MUST 读取已持久化的上一轮 ledger（MUST NOT 依赖会话上下文记忆）；同一 finding 跨轮 MUST 沿用上一轮 ID（`status` 为 `carried` 或 `residue`），MUST NOT 铸造新 ID、MUST NOT 重编号、MUST NOT 作为 New 列出；同一 ID MUST NOT 分配给不同 finding；上一轮 ledger 的每个 ID MUST 在第 N+1 轮 ledger 出现（MUST NOT 静默删除旧 ID；误报以 `rejected` + 理由保留历史）。上一轮已关闭的 finding（`disposition: "fixed"` 或 `"rejected"`）在第 N+1 轮 MUST 以 `status: "carried"`、`round: N+1` 保留，disposition 保持不变（`rejected` 保留非空 `reason`）；保留的 `rejected` 行不要求 digest 条目。**权威轮与无权威轮分支**：权威轮 = 该 ID 首个（first）以 `disposition: "fixed"` 且该轮 digest 条目经 C-18 核对为 `match` 的轮次（经 C-18 re-anchor 转换后「当前权威轮」= 取代旧权威轮的最新权威轮，见 C-18），权威轮条目 = 该轮 `digest.json` `entries[ID]`；① 存在权威轮时，第 N+1 轮 `digest.json` `entries` MUST 原样携带权威轮条目（`locus`/`after_text`/`sha256` 逐字相同），除非本轮提交新的结构有效且核对为 `match` 的条目按 C-18 re-anchor 取代旧权威轮；② **无权威轮时**（上一轮 `fixed` 声明从未搭配过 `match` 条目，如缺 digest/`stale`/`invalid`）：保留行仍计 Carried over（不计 Resolved）；若最近一次 `fixed` 声明轮次有条目，`entries` MUST 原样携带该条目并标 `unverified`（不构成 `match`、不关闭门禁、不计 Resolved）；若该轮无条目（`missing-digest`）则无条目可携带（该例外不构成 fixed、不计 Resolved、不关闭门禁，见 C-10/C-18；声明 `fixed` ≠ 计入 fixed/Resolved）；本轮 MAY 为该 ID 补交一条新的结构有效 digest 条目，经 C-18 核对为 `match` 时本轮成为首个权威轮（Resolved 在本轮成立），否则仍计 Carried over。(FR-009)
- **C-12** (C/H-only residue rows): C/H-only 的 round 2 MUST 把上一轮所有 open `MEDIUM`/`LOW` finding 作为 residue row 列入 ledger（同 ID、`status: "residue"`、封闭词表内 `disposition` 与非空 `reason`）；residue row 集合 MUST 与上一轮 open MEDIUM/LOW 集合相等；否则该轮 MUST NOT 被读作关闭门禁；notes 文件的散文残留不构成门禁输入。(FR-008)
- **C-13** (rerun delta derivation): Resolved / New / Carried over MUST 能由前后两轮持久化记录确定性派生且三桶互斥：**New** = 本轮首次出现（前轮不存在）的 ID（新 ID 即使本轮即声明 `fixed`+`match` 也只归 New，不计入 Resolved）；**Resolved** = 上一轮已存在的 ID 中，(i) 本轮 `disposition: "fixed"` 且本轮 digest 核对为 `match` 的 ID，或 (ii) 存在权威轮并按 C-11 以 `status: "carried"`、disposition 不变保留（携带条目核对仍为 `match`，或按 C-18 re-anchor 提交新 valid+`match` 条目成为新权威轮）的 ID（Resolved 跨后续轮持久）；**Carried over** = 前后两轮均出现、本轮未获有效 `fixed` 证据（无本轮 `match`、无仍 `match` 的权威轮携带条目/re-anchor `match`）、且 disposition 非 `rejected` 的 ID；互斥规则：New 与 Resolved 以「前轮是否存在」区分、New 与 Carried over 以「是否前轮已存在」区分、Resolved 与 Carried over 以「是否存在有效 `fixed` 证据」区分，保留的 `rejected` 行排除出 New/Carried over/Resolved 三桶；只有带 `fixed` disposition 且带通过 C-18 核对 digest 证据的 finding 才可计入 Resolved；缺 digest/`stale`/`invalid` 的 `fixed` 声明 MUST NOT 计入 Resolved（归 Carried over；无权威轮的上一轮 `fixed` 行在补交 valid+`match` 条目之前归 Carried over）。(FR-009)
- **C-14** (round record required fields): `<spec-dir>/analyze-reports/round-<NN>/round.json` MUST 为 JSON 对象且含必填字段：`schema_version`（1）、`round`（整数，与目录 `<NN>` 一致）、`recorded_at`（ISO-8601 UTC 时间戳）、`mode`（`full` | `c-h-only`）、`verdict`（`findings` | `zero-findings`）、`scope`（轮次输入范围标识）、`passes_run`（检测 pass 清单）、`sampling`（零 finding 抽样/证据范围）、`touched_loci`（`path:line` 集合）、`reused_domains`（条目形如 `{"path": "<仓库相对路径>", "sha256": "<文件字节 SHA-256 小写 hex>"}`）、`carried`（逐 carried finding 的 `{"id", "disposition", "reason"}`）；增量复检方法仍归 `skills/internal/analyze-artifacts/SKILL.md` § Incremental re-check protocol。(FR-010)
- **C-15** (incremental round record persistence and retention): 增量复检轮 MUST 把 `touched_loci`、`reused_domains` 与逐 carried finding 的 `disposition`/`reason` 持久化到该轮 `round.json`（MUST NOT 只写在对话里）；每轮记录 MUST 永久可检索（按路径/轮次定位）；新一轮 MUST NOT 销毁、覆盖或修改上一轮目录，无自动清理上限。(FR-010)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-07 | FR-006 | ID 正则、唯一性、跨轮不复用 fixture |
| C-08 | FR-007 | 最小必填字段 + 条件 reason/C/H 验证字段断言 |
| C-09 | FR-007, FR-011 | locus 解析器与行存在性校验 |
| C-10 | FR-008 | disposition 封闭集与 reason 必填判定 |
| C-11 | FR-009 | 两轮 fixture ID 沿用、无静默删除、已关闭行保留与权威轮条目携带（含无权威轮分支与首个权威轮确立） |
| C-12 | FR-008 | C/H-only 残留集合相等断言 |
| C-13 | FR-009 | 两轮 ledger 差与 disposition 派生断言（三桶互斥、Resolved 跨轮持久、保留 rejected 排除、无权威轮归 Carried over） |
| C-14 | FR-010 | round.json schema 字段断言 |
| C-15 | FR-010 | 增量字段持久化 + 前轮目录字节不变断言 |
