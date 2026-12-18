# Analyze Round 1 — Package `analyze-a2` Findings

- Line: `131-pre-action-structure-review` · Run: `r20261218T024027Z-131a` · Package: `analyze-a2`
- Read domain: `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md`
- Write surface: this file only (read-only analysis; no artifact modified)
- Concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
- Anomaly line: 未发现异常（无就地修复）

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 4 |
| LOW | 6 |
| Total | 10 |

## Findings

### a2-F001
- id: `a2-F001`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/plan.md:412-423` § Success Criteria Acceptance Coverage vs `.specify/specs/131-pre-action-structure-review/feature-ref.md:53-64` § SC → Evidence 映射
- statement: 同一组 SC→契约条款映射在两张 plan-owned 表中 10 行有 5 行不一致（SC-002/004/005/006/009），下游按任一表编制 SC 验收证据会得到不同的条款集合。
- evidence: SC-002 plan=C-02/C-03/C-13 vs feature-ref=C-02,C-03,C-08,C-13,C-23；SC-004 plan=C-12/C-17 vs feature-ref=C-12,C-17,C-22；SC-005 plan=C-18/C-19/C-22/C-23 vs feature-ref=C-18,C-19,C-23（少 C-22）；SC-006 plan=C-02/C-16 vs feature-ref=C-02,C-04,C-16,C-22；SC-009 plan=C-06/C-19 vs feature-ref=C-06,C-19,C-24。逐行取两表条款集合并集差可复算，5/10 非空。
- propagation_surface: 计划 → 任务 / 实现（SC 验收证据映射）

### a2-F002
- id: `a2-F002`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/data-model.md:109` (I-04)、`:72` (E-7 class_evidence)、`:131-132` (V-08/V-09)
- statement: I-04 要求 `must-not-decompose` 的 `class_evidence`「具名该形态」，但 V 校验面只定义「非降级时须非空」（V-08）并把 I-04 整体转给 V-09，未给出「具名」的可判定谓词（子串、token 或 deciding_shape 关联），引擎无法实现确定判定。
- evidence: E-7 对 `class_evidence` 仅「非降级时须非空」；V-08 只查缺失/空白；V-09 仅「类-形态矛盾（I-04 任一款）」。是否由契约 C-16 补齐属 `cross-domain`（未读，不作判定依据）。
- propagation_surface: 计划 → 实现 / 测试（判定引擎 class-shape）

### a2-F003
- id: `a2-F003`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/131-pre-action-structure-review/data-model.md:111` (I-06)、`:52-59` (E-5)
- statement: I-06「每个准入 unit 有且至少一条理由行」混用「恰一」式措辞与「至少一」；E-5 未规定同一 unit 可否多行理由、轴形态与义务形态行能否共存、重复轴行是否合法——引擎对多行/重复行判定语义欠指定。
- evidence: I-06 原文「有且至少一条」；E-5 仅给单行形态判据，无每 unit 行数上限或去重规则；V-12 仅「粒度理由缺失/无效（I-06）」。
- propagation_surface: 计划 → 实现 / 测试（判定引擎 degree-rationale-incomplete）

### a2-F004
- id: `a2-F004`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/data-model.md:72,74` (E-7)、`:130-133` (V-07/V-08/V-10)
- statement: 块级标量 `class_evidence` 与 `graph_digest` 的类型/空值失败映射未闭合：E-7 要求 graph_digest「非空字符串」，但 V-07 类型错误清单未覆盖二者非字符串或空串归属（input-missing / input-out-of-domain / digest-mismatch 未定），与 V-06 对 class「非文本」的显式映射不对称。
- evidence: V-07 类型/越域枚举含 class、deciding_shape、degradation_reason、units、粒度/拒绝行、supersession、顶层 units、条件字段，未列 class_evidence、graph_digest；V-06 仅显式列 class 非文本。E-7 line 74「非空字符串」、line 72「非必填但非降级时须非空」。
- propagation_surface: 计划 → 实现 / 测试（输入错误码映射）

### a2-F005
- id: `a2-F005`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/plan.md:47` (PA4) vs `:344-352` (F-8)
- statement: PA4 把 Fact Impact Sweep 的 coincidental 命中范围写作「F-1…F-7」，但 sweep 实际含 F-1…F-8（F-8「Total Features」存在且为 coincidental 命中）；引用范围漏一项。
- evidence: `plan.md` § Fact Impact Sweep 中 `### F-` 标题计数 = 8（F-8 起于 line 344）；顶部 Reading（line 284）只写「affected: 1 … F-1…F-4 零命中」。
- propagation_surface: 计划 → 任务（引用范围）

### a2-F006
- id: `a2-F006`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/quickstart.md:109` (E-8 前提) vs `.specify/specs/131-pre-action-structure-review/plan.md:39` (Constraints)
- statement: E-8 写 `<implement-entry-baseline>`「plan 阶段记录，见 plan.md」，但 plan.md 只给出定义「基线参照物 = implement 入口提交」（line 39），无记录值或记录位；指向的“记录”在 plan.md 不存在。
- evidence: quickstart.md line 109 原文；plan.md line 39 原文；plan.md 全文无 `implement-entry-baseline` 字面量。
- propagation_surface: 计划 → 实现（E-8 基线核验）

### a2-F007
- id: `a2-F007`
- severity: LOW
- category: coverage gap
- artifact: `.specify/specs/131-pre-action-structure-review/quickstart.md:21-30` (S-2) vs `.specify/specs/131-pre-action-structure-review/plan.md:245-258` (EAS scenario members)
- statement: quickstart S-2 表只列 4 个 seeded 场景（+ over-split 两腿）并称「每个场景的机器可判结果…由 expected.json 载明」，但 EAS 的 11 个基础 scenario 中 6 个（single-writer、fixed-order、no-carrier、bot-request、reentry、degraded-facts）在 quickstart 中从未以 fixture/期望出现，而 plan SC-003/SC-006 与 feature-ref 以其为验收证据路径。
- evidence: EAS scenario 目录去重 = 11（plan.md:233-258）；quickstart S-2 表行 = 4（typo-fix / multi-artifact / atomic-acceptance / over-split）；缺失 6 个仅见于 plan.md:245-256 与 feature-ref.md:60。
- propagation_surface: 计划 → 评审 / 验收（quickstart 场景覆盖）

### a2-F008
- id: `a2-F008`
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/research.md:31,33,63`、`:82-95` (Measurements)
- statement: research 的 Q 节含无 M 行背书的量化断言，违反头部「所有命令…可复算 / 逐条原始输出汇总」声明：`contract.yaml`（110 行）无对应 M 行；Q2 引 `test_concurrency_declarations.py:191` 而 M-07 只记 `:104`；Q6 的 `THRESHOLD_SCAN_SURFACES` 断言无命令读数；plan F-5/F-6/F-7 追加的行号（44/285/461、66/76、:191）也超出 M-07 的 463-466 读数。
- evidence: M-01…M-12（research.md:82-95）命令列均未覆盖上述条目；M-07 reading 仅 `test_concurrency_declarations.py:104` 与 `test_declaration_facts.py:463-466`。
- propagation_surface: none

### a2-F009
- id: `a2-F009`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/131-pre-action-structure-review/quickstart.md:28` (multi-artifact)、`.specify/specs/131-pre-action-structure-review/data-model.md:33-44` (E-3)、`:108` (I-03)
- statement: quickstart 把「写域不相交、verifier 相异」列为 multi-artifact 场景期望，但 data-model 未定义写域互斥或 verifier 唯一的不变量/校验规则（E-3 verifier 仅「规则按指针」，V 表无对应项），是否由引擎判定、违反时出何种 finding 未指定。
- evidence: E-3 仅给 write_domain/verifier 类型约束；I-01…I-13、V-01…V-16 无写域互斥/verifier 相异条目；quickstart.md line 28 原文。可能由 `cross-domain` 的 FR-012/owner 文档承载（未读，不作判定依据）。
- propagation_surface: 计划 → 实现 / 测试（scenario 期望）

### a2-F010
- id: `a2-F010`
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/data-model.md:15` (E-1 coordination_cost)、`:57` (E-5)
- statement: E-1 声明 `obligations` 行为 `token` + `evidence_form` 两字段映射，但 E-5 义务形态判据只检查 `obligation` ∈ token 集且 `evidence` 非空，无任何校验规则或输出引用 `evidence_form`；该字段在判定面上是否有消费者未指定。
- evidence: E-1 line 15 原文；E-5 line 57 原文；V-01…V-16 与 E-9 输出字段均不含 evidence_form。
- propagation_surface: 计划 → 实现（判定语义）

## Verified In-Domain Counts (no finding)

- Expected Artifact Set 成员行数 = 77（`plan.md:185-261`），与 SC-010 包含性封闭口径一致；夹具分解 17 records + 5 mutations + 26 scenarios = 48 与 EAS/Phase 1 摘要一致。
- 契约条款分区 7+6+7+4 = 24（C-01…C-24）；data-model E/I/V = 11/13/16；research Q/M = 8/12；Decision Tensions T-001…T-003 位于 `## Constitution Check` 与 `## Project Structure` 之间、ID 递增且六字段齐备。
- quickstart 示例 E-1…E-9 的 fixture/测试路径均在 EAS 中可定位；E-8 的集成 owner 9 文件与 T-001 / research M-03 列表一致；research M-01…M-12 与 plan 引用的主要读数（行数、镜像计数、H2/预算、Inherited Blockers 6 行）逐项对齐。

## Cross-Domain Notes (not used as judgment basis)

- `requirements.md`（FR/SC/假设/RS/EP 计数、Clarified Declared Value Domains、CL-01…CL-09、SC→US 场景定位符）、`.specify/constitution.md` v1.23.0 的 26 条原则原文、`contracts/*.contract.md` 条款内容（含 C-07 双重引用、C-16 是否定义「具名」谓词、`shape_serial_codes` 精确 token）、`tests/` 行号与断言、`effective-concurrency.yaml` 语义、`acceptance-hardening.md` 对 EP-005（unverified 且 Decision「—」）的 invalid-row 规则：均在读域外，未读、未作判定依据。
