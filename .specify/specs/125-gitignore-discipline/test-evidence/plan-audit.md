# Plan-stage same-author audit — 125-gitignore-discipline

**Date**: 2026-12-14 · **Stage base**: `388d6ff87` · Owner of the gate: `.specify/shared/workflow/objective-analysis-gate.md`
**Same-author condition**: held — the plan-stage design artifacts (`plan.md`, `research.md`, `data-model.md`,
`quickstart.md`, `contracts/*.md`, `feature-ref.md`) were written by the plan-stage agent in the current
session (multi-pass: single template fill, then two dangling-reference tokens corrected after gate runs,
then contract wording additions). Detection was delegated to TWO fresh-context, strictly read-only
subagents with disjoint scopes (Constitution compliance / post-generation quality & integrity); each brief
named the same-author condition, required the propagation surface as the FIRST field of every finding and
severity derived from it, and asked for an explicit `ANOMALY:` first line on failure.

## Direction audit（XXII，T0/T1）

- 规则面重读：unattended / 不确认 / 只提交本特性产物 / 不 push / worktree 唯一写面 / 不写 `journal.md` /
  plan 阶段不落实现改动 / 文档型阶段不跑测试（E3 `not-run-docs-only`）/ 确定性门读数落 `plan-gates.txt`——
  全部在轨。
- 产物面：`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`contracts/`（5 份 24 条款）、
  `feature-ref.md`、`test-evidence/{research-measurements.txt,plan-gates.txt,plan.jsonl}`；注册表
  `Draft → Planned`（`feat/125` 行 + 详情文件 + `## Planned Delivery` 指针）。
- 偏差披露：① `requirements.md` FR-005 一处外部测试条款记号澄清（避免被解析为未定义契约条款；不改语义，
  两级 requirements 门复跑 pass）；② 本阶段测试预算 `not-run-docs-only`，未运行 pytest；③ 同作者审计派发
  记录见下节。
- 判定：`on-track`。

## Audit A — Constitution compliance（scope: plan.md Constitution Check + 设计产物）

- **Verdict**: `constitution-audit: FINDINGS (14 findings)` → 全部逐条处置（0 条未处置；无 validation 降级轮，downgrade rate 不适用 / 0）。
- **已修正（13 条，就地改动）**：
  1. IV 行改为 `✅ Pass`（本特性交付行为门控脚本 + 行为/结构守卫，不属模板类豁免）；Constitution Check 25/25 Pass；Complexity Tracking 改 `N/A`（同时撤回对 119 的陈旧 Partial 引用）。
  2. Summary Fidelity ledger 改按 owner 形态：`source_span` / `kind` / `target_span`（`renamed` 带 `reason`），按原文序覆盖四要件类（含受众与受益）；`Gitignore Discipline（忽略纪律）` 记为 `renamed`（非委托原词，保留 `.gitignore` 原词别名）；row XVIII/XXV 证据同步。
  3. T-002 `pole_b` 改为竞争约束（单遍查询经济性）；T-002 `expected_sacrifice` 绑 `SC-006 Source ↑` 的可观测读数并只引一个 SC 源；`revision_trigger` 给测量载体。
  4. T-003 `pole_b` 改为竞争约束（最小封闭错误契约）；T-003 `discriminating_evidence` 改为已实测的 git 原语观测（rc=128 + stderr）而非未建脚本动作。
  5. EP-005 premise/evidence 收紧为「既有断言针对本线保留的对象 + 逐文件断言面读取」。
  6. Project Structure `requirements.md` 注释改为「plan 仅对 FR-005 做一处记号级引用澄清」；PA5 补全 node id `test_c26_generator_skill_carries_the_mandate_entry`（C-06 同步）。
  7. F-8 的 `test_pinning_distribution.py:534/535` 引用文本改为实际行文本；row XVII 测量路径改为 `~/tmp/125-gitignore-discipline/plan-probe/`。
- **已闭环（1 条，时序性）**：`test-evidence/plan-audit.md` 在审计时尚未落盘；本文件现已创建并记录两轮审计与处置。
- **复核**：修改后重跑 `pre-analyze-check --stage plan` → pass（0 error，advisories 全部为预期 missing-path）；`validate-decision-tensions` → 0 error / 0 warning（3 records）。

## Audit B — Post-generation quality & integrity（scope: plan/research/data-model/quickstart/feature-ref/contracts）

- **Verdict**: `postgen-audit: FINDINGS (8 findings)`（审计快照 2026-12-14T13:28:54Z；另有两条审计期间已就地修正的缺陷不重列：requirements 树注释、feature-ref 重钉测试文件数）；全部逐条处置（0 条未处置；无 validation 降级轮，downgrade rate 不适用 / 0）。
- **已修正（8 条）**：
  1. `feature-ref.md` FR-007 行补 `contracts/gate-interface.contract.md`（C-09 定义处）。
  2. `owner-page-rules.contract.md` 头部 `**FR 覆盖**` 收窄为实际被条款引用的 13 个 FR（移除 FR-002/003/008）；逐契约「头部覆盖 = 引用并集」复算一致。
  3. `guard-and-wiring.contract.md` 头部补 FR-020（C-24 已引用）。
  4. `plan.md` Fact Impact Sweep `**Record shape**` 改指 `templates/plan-template.md` § `## Fact Impact Sweep`（record-shape owner），声明本 spec 契约/data-model 不另细化。
  5. `guard-and-wiring.contract.md` C-23 与 `data-model.md` I-10 对齐 `plan.md` 约束：变更集 ⊆ EAS **∪ 证据落点类**（`test-evidence/` 与 `notes/` 带日期证据），允许差异集由被编辑源 + `sync-mirrors.py` / `generate-instructions.sh` 依赖映射派生，覆盖 EAS 四类成员；逐路径归类判据。
  6. `owner-page-rules.contract.md` C-15 的 `authority` 语法与 C-12 精确对齐（`user: <非空引文/指针>` / `record:<仓库根相对 .md 路径>#<非空具名裁定>`）。
  7. C-16 笔误「违规定 MUST」→「违规 MUST」。
  8. 契约条款补 `[[STR-001]]` / `[[STR-002]]` 引用（gate-interface C-09/C-11/C-13、governance-landing C-05、owner-page-rules C-15/C-19），符合 Shared Strings citation convention。
- **复核**：修改后重跑 `pre-analyze-check --stage plan` → pass（0 error / 80 advisories，全部预期 missing-path）；`validate-decision-tensions` → 0 error / 0 warning；逐契约头部 FR 覆盖与引用并集一致、feature-ref FR→条款与文件列逐行一致。
- **报告条件**：same-author condition 成立；detection 按不相交作用域拆为两席（Audit A 宪法合规 / Audit B 生成后质量与完整性）；validation 未另设独立席位（单波检测 + 作者按条修正并复跑确定性门）；downgrade rate 不适用（0 条被降级，0 条被驳回）。

