# Plan-stage same-author audit — 127-deterministic-checklist-gate

**Date**: 2026-12-16 · **Stage base**: `ab0cf3a9e` · Owner of the gate: `.specify/shared/workflow/objective-analysis-gate.md`
**Same-author condition**: held — the plan-stage design artifacts (`plan.md`, `research.md`, `data-model.md`,
`quickstart.md`, `contracts/*.md`, `feature-ref.md`) were written by the plan-stage agent in the current session
(multi-pass: plan.md filled in segments, EAS fan-out rows inserted mechanically, then consistency edits). Detection was
delegated to TWO fresh-context, strictly read-only subagents with disjoint scopes (Audit A: Constitution compliance over
`plan.md` + `.specify/constitution.md`; Audit B: post-generation quality & integrity over `research.md`,
`data-model.md`, `contracts/*.md`, `quickstart.md`, `feature-ref.md`). Each brief named the same-author condition,
required the propagation surface as the FIRST field of every finding with severity derived from it, carried the fast-fail
injection clause, and asked for an explicit `ANOMALY:` last line.

## Direction audit（XXII，T0/T1）

- 规则面重读：unattended / 不确认 / 只提交本特性产物 / 不 push / worktree 唯一写面 / 不写 `journal.md` / plan 阶段不落
  实现改动 / 文档型阶段不跑测试（E3 `not-run-docs-only`）/ 确定性门读数落 `plan-gates.txt`——全部在轨。
- 产物面：`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`contracts/`（5 份 42 条款）、`feature-ref.md`、
  `test-evidence/{research-measurements-2026-12-16.txt, plan-gates.txt, plan-audit.md, plan.jsonl}`；注册表
  `Draft → Planned`（`features.md` 127 行 + 详情文件 + `## Planned Delivery` 指针）。
- 偏差披露（纠正类，已就地修正并复跑）：① EAS 扇出行注入脚本的 `str.replace` 误替换了 Fan-out closure 说明句中的
  同名标记，造成 250 行重复且切碎说明句（审计 A 捕获；已删除误插块并恢复说明句，EAS 292 行唯一、零重复）；
  ② 按审计 A 补入标准成员 `tasks.md` 行；③ F7/F13 的 pattern 与 command 不完全同构已校正；④ `file-line` 检查 label
  按 FR-008/Edge Cases 统一（`file:line` 仅指引用语法，与 SC-001 习惯称法注明同源）；⑤ C-28 调用命令补 `--json`；
  ⑥ 三份契约头 `**FR 覆盖**` 补齐引用并集；⑦ research M-19 重编为 M-20 与测量文件对齐。
- 判定：`on-track`。

## Audit A — Constitution compliance（scope: plan.md Constitution Check / Decision Tensions / structure tables）

- **Verdict**: `AUDIT-A-VERDICT: FINDINGS (5)` → 全部逐条处置（0 条未处置；无 validation 降级轮，downgrade rate 不适用 / 0）。
- **已修正（5 条，就地改动）**：
  1. **blocking** — EAS 机械注入在 Fan-out closure 说明句内误替换同名标记，产生 250 条重复成员行并切碎说明句 → 修复：删除误插块、恢复单句说明；程序复核 EAS 292 行唯一、零重复（`rows 292 unique 292 dups 0`）。
  2. **blocking** — `**Declaration form**: standard` 缺标准成员 `tasks.md` 行（`review-feature-quality` § Segment A 七成员集）→ 修复：新增 `.specify/specs/127-deterministic-checklist-gate/tasks.md | standard-spec-stage | create` 行。
  3. **blocking** — F13 的 pattern 与 command 不同构且 hit 列表不完整可复现 → 修复：F13 重写为可复算零命中事实（pattern `'87 units|108 per-tool|60 skill mirrors'`，command `grep -rnE '87 units|108 per-tool|60 skill mirrors' tests/ --include='*.py'`，实测 rc=1），说明仍标注表面集由 filesystem glob 派生。
  4. **advisory** — F7 pattern 含 `2500` 但 command 未含 → 修复：pattern 去掉 `2500`，与 command 严格同构。
  5. **advisory** — F7 两条 affected 的 expected re-pin 措辞含问号不落实 → 修复：写明 `~2135 B` → `~2409 B`（2389 B baseline + 20 B）与 `~1777 B` → `~2028 B`（2008 B baseline + 20 B），阈值常量不变、implement 重测确认。
- **复核**：修复后重跑 `pre-analyze-check --stage plan` → pass（0 error / 47 expected missing-path advisories）；`validate-decision-tensions.py` → 0 error / 0 warning（3 records）；Constitution Check 26 行全 Pass；EAS 292 行唯一。

## Audit B — Post-generation quality & integrity（scope: research / data-model / contracts / quickstart / feature-ref）

- **Verdict**: `AUDIT-B-VERDICT: FINDINGS (10)` → 全部逐条处置（0 条未处置；无 validation 降级轮，downgrade rate 不适用 / 0）。
- **已修正（10 条，就地改动）**：
  1. **blocking** — 第四项结构检查 label 在需求/设计中 `file:line` vs `file-line` 混用 → 修复：按 FR-008/Edge Cases 规范名把检查 label 统一为 `file-line`，`file:line` 仅指被解析的引用语法并在 C-12 / data-model E-4 注明与 SC-001 习惯称法同源；plan/data-model/contracts/quickstart 同步（`file:line` 仅保留于语法/字段/标题语境）。
  2. **advisory** — C-28 调用命令缺 `--json` 却要求落 `--json` 载荷 → 修复：C-28 调用改为 `... --requirements <requirements.md> --json`（其 `--json` 载荷即该次输出）。
  3. **advisory** — `engine-interface.contract.md` 头部 FR 覆盖缺 FR-008（C-04 引用）→ 修复：头部补 FR-008。
  4. **advisory** — `template-methodology-wiring.contract.md` 头部缺 FR-023（C-32 引用）→ 修复：头部补 FR-023。
  5. **advisory** — `adjacent-distribution-guard.contract.md` 头部缺 FR-019（C-40 引用）→ 修复：头部补 FR-019。
  6. **advisory** — `feature-ref.md` FR-014 行缺 `contracts/engine-interface.contract.md`（C-07 所在）→ 修复：补入契约文件列。
  7. **advisory** — C-15 常量枚举缺 `QUESTION_AUXILIARIES` / `PREDICATE_LEADERS` → 修复：C-15 枚举补齐。
  8. **advisory** — data-model E-2 识别正则接受 `*`/`+` 列表符，宽于 FR-005 → 修复：限制为 `^\s*-\s*\[[ xX]\]`（canonical 正则同步收紧）。
  9. **advisory** — research M-02 行号区间 `495–505` 错（`_sig_configure(parser)` 在 510）→ 修复：改 `495–510`。
  10. **advisory** — research M-19（依赖声明块格式）与测量文件 M-19（门读数）号段冲突 → 修复：research 该条重编为 M-20；测量文件新增 M-20；plan 的 `M-01…M-19` 引用统一改 `M-01…M-20`。
- **复核**：逐契约头部 FR 覆盖 == 条款引用并集（程序核对 5/5 相等）；feature-ref 28 行 FR→条款与条款实际引用完全一致（28/28）；EAS 292 行唯一、无残留占位符；`clause_extract.py` 五份契约均 `md-bold-closed`、42 条款 C-01…C-42；`pre-analyze-check --stage plan` pass（0 error / 47 advisories）。

## 报告条件

- same-author condition 成立；detection 按不相交作用域拆为两席（Audit A 宪法合规 / Audit B 生成后质量与完整性），两席均返回 `ANOMALY: none`。
- validation 未另设独立席位（单波检测 + 作者按条修正并复跑确定性门/程序核对）；downgrade rate 不适用（0 条被降级，0 条被驳回）。
- 全部 15 条发现（3 blocking + 12 advisory）均已处置并记录于本文件；无未处置项。
