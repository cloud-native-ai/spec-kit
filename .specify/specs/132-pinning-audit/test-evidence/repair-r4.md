# repair-r4 — analyze round 4 gate repair (132-pinning-audit)

- **Line / Feature**: `132-pinning-audit` (Feature 132 Pinning Audit)
- **Stage**: analyze gate repair loop 4 (`repair-r4`, non-`/speckit.*` stage command)
- **Date**: 2026-12-18
- **Inputs**: `.specify/specs/132-pinning-audit/test-evidence/analyze/r4-a{2,3}-findings.md`; verification verdicts `wp/132-pinning-audit-verify-{r4-a2-f001,r4-a3-f001}.verdict.json` (confirm 2 / downgrade 0 / reject 0; both `severity_after: HIGH`)
- **Harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- **Plan constraint**: plan_constraint=active; approved_baseline_commit=010780aed
- **Anomaly line**: 未发现异常

## Findings → fixes (closure)

### r4-a2-F001 — HIGH · inconsistency — **closed**

- **Defect**: 同一 `emphasis-incomplete` finding 在「`sites` 列出的站点无 pin 声明」情形下的 `identity` 被两处规则赋予互斥取值——`data-model.md:64` (E-5a) 取该缺失站点条目，`data-model.md:75` (E-6 字段表) 取声明 site locator，而 `data-model.md:77` (E-6 标签锚点) 又把该情形锚定在 emphasis 声明（C-06 同锚点、C-13 同「声明级 finding 锚在报告声明（path/line/site 作 identity）」）。
- **Fix (single resolution: identity = 锚点声明的 site locator, no explicit exception)**:
  - `data-model.md:64` (E-5a): 「`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`（identity = 该缺失站点条目）」→ 「`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`（锚在相关 emphasis 声明；identity = 该 emphasis 声明的 site locator，见 E-6）」.
  - `data-model.md:75` (E-6 字段表 `identity`): 「声明类 finding 为声明 site locator；`unreadable-carrier` 为 `—`」→ 「声明类 finding 为锚点声明的 site locator；`unreadable-carrier` 为 `—`」.
  - `data-model.md:77` (E-6 `emphasis-incomplete` 锚点): 「锚在相关 emphasis 声明」→ 「锚在相关 emphasis 声明，identity 为该 emphasis 声明的 site locator」.
- **Closure basis**: 同一情形三处（E-5a / E-6 字段表 / E-6 标签锚点）唯一取值 = 锚定的 emphasis 声明的 site locator；与通用规则「声明类 finding identity = 锚点声明的 site locator」一致（E-5b / V-12 / C-06 锚点 / C-13 / T022 同句均无互斥）。删除 E-5a 的 `identity = 该缺失站点条目` 覆盖后，全树无其他 `缺失站点条目` 引用（仅原 data-model.md:64 一处）；无需在契约 / 任务另加例外。

### r4-a3-F001 — HIGH · inconsistency — **closed**

- **Defect**: C-17 把唯一允许的子进程限定为「预算委派对既有 `skill-shape.py` 的一次调用」（`audit-entry.contract.md:25`），而 C-09 要求 `skills` 族载体按 `<carrier>` 逐个委派调用 `skill-shape.py`（`declaration-and-emphasis.contract.md:27`）；≥2 个携带 inline pin 的 skills 载体场景下两条约束对同一对象（预算委派子进程调用）互相排斥。同句「一次」措辞亦残留在 `research.md:43` (R9) 与 `data-model.md:151` (V-16)。
- **Fix (subprocess cap restated per-carrier: one invocation per inline-pinned skills carrier, total = carrier count)**:
  - `contracts/audit-entry.contract.md:25` (C-17): 「唯一允许的子进程是预算委派对既有 `skill-shape.py` 的一次调用（C-09）。」→ 「唯一允许的子进程是预算委派：每个携带 inline pin 的 `skills` 族载体恰调用一次既有 `skill-shape.py <carrier> --json`（C-09；总调用次数 = 该等载体数，无其他子进程）。」.
  - `contracts/declaration-and-emphasis.contract.md:27` (C-09): 「`skills` 族载体 MUST 委派既有 owner `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json`（…）」→ 「每个携带 `kind: pin` `form: inline` 声明的 `skills` 族载体 MUST 各委派既有 owner `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json` 一次（…）」.
  - `tasks.md:201` (T025): 「skills family delegates existing `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json` (rc 10 → …)」→ 「… `skill-shape.py <carrier> --json` once per inline-pinned skills carrier (total invocations = carrier count; rc 10 → …)」.
  - `tasks.md:203` (T027): 「sole subprocess is the budget owner call;」→ 「sole subprocess is the budget owner delegation: exactly one `skill-shape.py <carrier> --json` call per inline-pinned skills carrier (total = carrier count);」.
  - `data-model.md:151` (V-16): 「唯一子进程为预算 owner 调用。」→ 「唯一允许的子进程为预算 owner 委派调用，每个携带 inline pin 的 `skills` 族载体恰一次（总次数 = 载体数，见 C-09 / C-17）。」.
  - `research.md:43` (R9): 「仅子进程为预算 owner 调用一次；」→ 「仅子进程为预算 owner 委派调用，每个携带 inline pin 的 `skills` 族载体恰一次（总次数 = 载体数）；」.
- **Closure basis**: 同一对象（预算委派子进程调用）在 C-17 / C-09 / T025 / T027 / V-16 / R9 的基数规则唯一：每个携带 inline pin 的 `skills` 族载体恰一次调用，总次数 = 该等载体数；N≥2 个 skills 载体 → N 次调用，C-17 与 C-09 同解、不再互斥。owner `skill-shape.py` 单次只接受一个 positional `<carrier>`，per-carrier 调用与其接口一致（verdict 证据）。`plan.md:36`「至多每内联载体一次子进程调用」是性能上界，与「每载体恰一次」相容；`requirements.md` FR-008 / FR-003 无基数措辞，未改。

## PLAN-EDIT declarations

PLAN-EDIT: .specify/specs/132-pinning-audit/data-model.md — r4-a2-F001 统一 `emphasis-incomplete`「列出站点无 pin 声明」情形的 identity 为锚定 emphasis 声明的 site locator（E-5a / E-6 字段表 / E-6 标签锚点三处一致）；并同趟对齐 r4-a3-F001 的 V-16 子进程基数措辞；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md — C-17 子进程上限从「一次调用」改为 per-carrier（每个携带 inline pin 的 `skills` 族载体恰一次，总次数 = 载体数），修复 r4-a3-F001；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md — C-09 明确每个携带 inline pin 声明的 `skills` 族载体各委派 `skill-shape.py <carrier> --json` 一次，与 C-17 per-carrier 基数同解；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/research.md — R9 同句对齐 per-carrier 子进程基数措辞（原「仅子进程为预算 owner 调用一次」改为每个内联载体恰一次、总次数 = 载体数）；分类=minor

## Non-plan-owned edits

- `.specify/specs/132-pinning-audit/tasks.md` — lines 201 (T025) 与 203 (T027) 对齐 per-carrier 预算委派基数措辞（C-17 / C-09）。
- Left unchanged: `requirements.md`（FR/SC 与 `**Input**` 逐字委托原文不动；本轮未改）、`Related Feature` 绑定、`.specify/constitution.md`、features 状态（保持 Planned）、`plan.md`（:36 已是「至多每内联载体一次」上界并与「每载体恰一次」相容；Expected Artifact Set 无新产物）、`quickstart.md` / `feature-ref.md`、其他契约、all checklists、checkpoints / journal / coverage-baseline。

## Gates readings (all measured, full output in `test-evidence/repair-r4-gates.txt`)

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → exit 0, `status: ok`, 369 lines / 30 definition rows / 8 shared strings, 0 error / 0 warning.
- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → exit 0, `PASS`, 0 error / 0 warning.
- `pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit --repo .` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage plan ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage tasks ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `decomposition-check.py --mode tasks --requirements ... --tasks ...` → exit 0, `decision=proceed`, fr_count 20 / task_count 48, reasons [].
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → exit 0, `status: ok`, 450 lines / 3 record(s), 0 error / 0 warning.
- `account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit` (no `--freeze`) → exit 0, `status: ok`, claimed clauses 33, FR universe 20 / FR claimed 20 / FR uncovered 0, `[clause-uncovered] pass (785)`, `[fr-uncovered] pass (0)`, `[clause-unparsable] fail (103)` (baseline-internal named-unparseable, 1 warning, non-blocking), `[coverage-baseline-delta] pass (0)`.
- Checklist not touched → `validate-checklist.py` not re-run.

## Closure summary

| Finding | Severity | Status |
|---------|----------|--------|
| r4-a2-F001 | HIGH | closed |
| r4-a3-F001 | HIGH | closed |

未发现异常
