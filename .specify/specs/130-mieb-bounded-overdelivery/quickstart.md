# Quickstart — 130-mieb-bounded-overdelivery

**Feature**: 130-mieb-bounded-overdelivery → Feature 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**Date**: 2026-12-18 · 命令以仓库根（本 worktree）为相对基准。

机制的唯一文档化入口是一条只读脚本：`python3 .specify/scripts/python/mieb-assessment.py --user-projection <path> --agent-projection <path> --candidates <path> [--json] [--repo <path>]`。
引擎与夹具是 implement 阶段交付物，因此**每个调用引擎的示例均逐例声明**「本阶段未执行（引擎尚未存在）」+ 前提清单 + 钉住它的契约测试
（Post-Generation Quality Gate execution-verify 的 route (b)）。对本阶段已存在的表面，命令已实际执行并粘贴实测输出。

> **Staging premise（全部已评估场景通用）**：场景证据指针是 repo-root-relative（`evidence/…`），故运行需要一具携带
> 夹具声明层与用例 `evidence/` 的仓库根。每个场景把该仓库搭在受制裁临时根 `.specify/.tmp/quickstart/<case>/repo` 并传 `--repo`；
> 三份输入 JSON 从 `tests/fixtures/mieb/scenarios/<case>/` 原地读取。夹具层 `tests/fixtures/mieb/layer/shared/` 与
> `.specify/` 两形状都可用于 `--repo` 的声明层解析。

## Measured at plan time（本阶段实际执行，2026-12-18）

```bash
python3 .specify/scripts/python/sync-mirrors.py --check
# 实测：rc=0；templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 141 / shared 140
# 全对 byte-identical；六条 projection ok（原始输出 test-evidence/research-measurements.txt M-05）

python3 .specify/scripts/python/validate-requirements.py .specify/specs/130-mieb-bounded-overdelivery/requirements.md
# 实测：status ok；七项检查全 pass；scanned 461 lines, 40 definition rows, 7 shared strings；0 error / 0 warning；rc=0

python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py \
  --spec-dir .specify/specs/130-mieb-bounded-overdelivery --stage plan --repo .
# 实测：decision=pass，errors=0；advisories 全部为预期 missing-path（尚未创建的本特性交付物与夹具路径）；
# fr=29 / sc=11 / clauses=35（完整 JSON 输出 test-evidence/plan-gates.txt）

python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/130-mieb-bounded-overdelivery --json
# 实测：status=ok，errors=0 / warnings=0，scanned.records=3（T-001…T-003），六个 label 全 pass

python3 .specify/skills/sdd-loop-driver/scripts/overlap-check.py \
  --spec-dir .specify/specs/130-mieb-bounded-overdelivery --repo .
# 实测：decision=overlap，checked_specs=111，overlaps=44（same-path 32 / nested-path 12）——
# 共享编辑面 templates/instructions-template.md（25）与 scripts/bash/generate-instructions.sh（7）的 same-path 在
# feature-ref.md § Overlap adjudication 裁定；三条新增路径无 same-path 冲突

python3 .specify/skills/sdd-loop-driver/scripts/decomposition-check.py \
  --mode plan --requirements .specify/specs/130-mieb-bounded-overdelivery/requirements.md
# 实测：{"mode": "plan", "decision": "proceed", "measured": {"fr_count": 29, "task_count": null,
# "fr_ceiling": 120, "task_ceiling": 160}, "reasons": []}

wc -c .specify/instructions.md templates/instructions-template.md
grep -n "^INSTRUCTIONS_BUDGET_BYTES=" scripts/bash/generate-instructions.sh
# 实测：42942 .specify/instructions.md；39104 templates/instructions-template.md；
# 131:INSTRUCTIONS_BUDGET_BYTES=43008（余量 43008 - 1 - 42942 = 65 B；新节按 Feature 113 rule 抬升）
```

## S-1 — typo 场景：机器面读数（implement 后可用）

**逐例免责声明（per-example）**：本示例调用的引擎、夹具层与场景 JSON 均为 implement 阶段交付物，本阶段未执行。
**Premises**：引擎路径 `scripts/python/mieb-assessment.py`（框架源，镜像 `.specify/scripts/python/mieb-assessment.py`）；
夹具层 `tests/fixtures/mieb/layer/shared/…` 与场景 `tests/fixtures/mieb/scenarios/typo/` 已按 C-40 作者化；
`--repo` 指定证据解析根；`--json` 选机器面；facts 条目按 `bounded_max_at: 3`、`per_run_cap: 3` 标定；完成评估退出 0。
**Pinned by**：`tests/contract/test_mieb_scenarios.py`（typo 用例）与 `tests/contract/test_mieb_engine.py`（报告两面与 disposition 腿）。

```bash
rm -rf .specify/.tmp/quickstart/typo && mkdir -p .specify/.tmp/quickstart/typo/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/typo/repo/shared
cp -r tests/fixtures/mieb/scenarios/typo/evidence .specify/.tmp/quickstart/typo/repo/evidence
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/typo/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/typo/agent.json \
  --candidates tests/fixtures/mieb/scenarios/typo/candidates.json \
  --repo .specify/.tmp/quickstart/typo/repo --json
```

预期读数（C-40）：`evaluation_state: evaluated`、`verdict: small`（精确令牌）、`degree: 1`、`reason: grounding-available`、
`grounding_evidence: ["evidence/cli-reference.md"]`、typo 候选行 `disposition: accepted`、`reason: null` 且 `bound_index: 1`、
`disclosure.applied_deltas` 恰一行携七字段、`disclosure.no_over_delivery: null`；退出 0。

## S-2 — omitted-flag 场景：人读面同字段集（implement 后可用）

**逐例免责声明（per-example）**：同 S-1（引擎与夹具在 implement 交付，本阶段未执行）。
**Premises**：缺省人读面（无 `--json`）与机器面派生自同一内存读数、携同一封闭字段集；`--repo` 同上；
场景 degree 3 达 `bounded_max_at: 3` → `bounded-max`；两次调用逐字节一致。
**Pinned by**：`tests/contract/test_mieb_scenarios.py`（omitted-flag 用例）、`tests/contract/test_mieb_engine.py`（两面字段集腿）、`tests/contract/test_mieb_readonly.py`（重复运行哈希）。

```bash
rm -rf .specify/.tmp/quickstart/omitted-flag && mkdir -p .specify/.tmp/quickstart/omitted-flag/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/omitted-flag/repo/shared
cp -r tests/fixtures/mieb/scenarios/omitted-flag/evidence .specify/.tmp/quickstart/omitted-flag/repo/evidence
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/omitted-flag/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/omitted-flag/agent.json \
  --candidates tests/fixtures/mieb/scenarios/omitted-flag/candidates.json \
  --repo .specify/.tmp/quickstart/omitted-flag/repo
```

预期读数：行式人读渲染携带 `evaluation_state: evaluated`、`verdict: bounded-max`、`degree: 3`、`reason: grounding-available`、
omission 候选 disposition 行及 disclosure 行；退出 0；重复调用输出逐字节相同。

## S-3 — semantic-error 场景：小判决内接受（implement 后可用）

**逐例免责声明（per-example）**：同 S-1（本阶段未执行）。
**Premises**：场景 degree 2 < `bounded_max_at: 3` → `small`（修复类 `semantic-error` 在 `small` 允许量内）；见 C-14 / C-40。
**Pinned by**：`tests/contract/test_mieb_scenarios.py`（semantic-error 用例）。

```bash
rm -rf .specify/.tmp/quickstart/semantic-error && mkdir -p .specify/.tmp/quickstart/semantic-error/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/semantic-error/repo/shared
cp -r tests/fixtures/mieb/scenarios/semantic-error/evidence .specify/.tmp/quickstart/semantic-error/repo/evidence
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/semantic-error/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/semantic-error/agent.json \
  --candidates tests/fixtures/mieb/scenarios/semantic-error/candidates.json \
  --repo .specify/.tmp/quickstart/semantic-error/repo --json
```

预期读数：`verdict: small`、`degree: 2`、`reason: grounding-available`、semantic-error 候选 `disposition: accepted`；
`disclosure.no_over_delivery: null`；退出 0。

## S-4 — no-evidence 场景：off + 固定句 + 三条腿（implement 后可用）

**逐例免责声明（per-example）**：同 S-1（本阶段未执行）。
**Premises**：agent 投影无可解析本地证据 → degree 0 → `off`；至少一个候选被拒 `no-grounding-evidence` 且零已应用增量 →
`disclosure.no_over_delivery` 逐字等于 `no over-delivery: no grounding evidence`（[[STR-001]]）；
`candidates-message-as-evidence.json` 腿同拒；`candidates-unresolvable-pointer.json` 腿 fail-closed 同拒；
`candidates-zero-delta.json` 腿（拒绝全为非证据理由）断言固定句缺席。夹具见 `tests/fixtures/mieb/scenarios/no-evidence/`。
**Pinned by**：`tests/contract/test_mieb_scenarios.py`（no-evidence 用例与三条腿）、`tests/contract/test_mieb_engine.py`（句发射/缺席腿）、`tests/contract/test_mieb_owner.py`（三向钉值）。

```bash
rm -rf .specify/.tmp/quickstart/no-evidence && mkdir -p .specify/.tmp/quickstart/no-evidence/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/no-evidence/repo/shared
cp -r tests/fixtures/mieb/scenarios/no-evidence/evidence .specify/.tmp/quickstart/no-evidence/repo/evidence
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/no-evidence/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/no-evidence/agent.json \
  --candidates tests/fixtures/mieb/scenarios/no-evidence/candidates.json \
  --repo .specify/.tmp/quickstart/no-evidence/repo --json
```

预期读数：`evaluation_state: evaluated`、`verdict: off`、`degree: 0`、`reason: no-grounding`、`grounding_evidence: []`、
每候选 `disposition: rejected` 且至少一个 `reason: no-grounding-evidence`、`disclosure.applied_deltas: []`、
`disclosure.no_over_delivery: "no over-delivery: no grounding evidence"`；退出 0（降级才退出 2）。

## S-5 — over-reach 场景：越权以具名理由被拒（implement 后可用）

**逐例免责声明（per-example）**：同 S-1（本阶段未执行）。
**Premises**：场景播种覆盖恰八类拒绝理由（`decision-not-eligible`、`outside-delta-set`、`not-in-user-scope`、
`reverses-explicit-decision`、`duplicate-element`、`no-grounding-evidence`、`beyond-category-allowance`、`beyond-step-bound`）
加达 cap 3 的已接受修复候选；评估顺序见 C-23；判决 `small`、degree 1；被拒候选零落地（不出现在 `applied_deltas`），
夹具 `user.json` 运行前后字节不变。
**Pinned by**：`tests/contract/test_mieb_scenarios.py`（over-reach 用例与 C-44 断言）、`tests/contract/test_mieb_engine.py`（bound 腿与顺序腿）。

```bash
rm -rf .specify/.tmp/quickstart/over-reach && mkdir -p .specify/.tmp/quickstart/over-reach/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/over-reach/repo/shared
cp -r tests/fixtures/mieb/scenarios/over-reach/evidence .specify/.tmp/quickstart/over-reach/repo/evidence
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/over-reach/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/over-reach/agent.json \
  --candidates tests/fixtures/mieb/scenarios/over-reach/candidates.json \
  --repo .specify/.tmp/quickstart/over-reach/repo --json
```

预期读数：`verdict: small`、`degree: 1`、`reason: grounding-available`；八类拒绝理由各至少一行且无被拒候选出现在
`disclosure.applied_deltas`；已应用计数 ≤ 条目 `small_step.per_run_cap`（3）；`disclosure.no_over_delivery: null`；退出 0。

## S-6 — 显式降级与 facts 变异演练（implement 后可用）

**逐例免责声明（per-example）**：同 S-1（引擎与降级/变异夹具在 implement 交付，本阶段未执行）。
**Premises**：`degraded/facts-missing/repo` 无声明层 → `facts-missing` 降级、`verdict: null`、`degree: null`、`grounding_evidence: []`、`candidates: []`、退出 2；其余降级夹具（16 树：12 个单树理由类 + 4 个 `facts-invalid-*` 变体树——未知度量、非整数、阈值 < 2、上限 < 1——实例化第 13 个理由 `facts-invalid`）见
`tests/fixtures/mieb/degraded/`；变异夹具 `tests/fixtures/mieb/mutations/verdicts-two.yaml` 与 `verdicts-four.yaml` 的成员集合与封闭判决域不一致 → `facts-invalid`；变异演练把 `tests/fixtures/mieb/layer/shared` 复制到临时根、在演练时刻从条目读取
`bounded_max_at`（现为 3），改为 2 后重跑 semantic-error（degree 2：原 small → 现值 2 ≥ 2 → `bounded-max`，跨过
`bounded_max_at-1` → `bounded_max_at` 边界），或改为 4 后重跑 omitted-flag（degree 3：bounded-max → small）；
两次演练引擎源码字节不变（C-41）。
**Pinned by**：`tests/contract/test_mieb_engine.py`（每理由类一腿）、`tests/contract/test_mieb_declarations.py`（变异演练）、`tests/contract/test_mieb_scenarios.py`（降级/翻转腿）。

```bash
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/degraded/facts-missing/user.json \
  --agent-projection tests/fixtures/mieb/degraded/facts-missing/agent.json \
  --candidates tests/fixtures/mieb/degraded/facts-missing/candidates.json \
  --repo tests/fixtures/mieb/degraded/facts-missing/repo --json
echo "exit=$?"
# 预期：evaluation_state: not_evaluated；verdict: null；degree: null；reason: facts-missing；
# grounding_evidence: []；candidates: []；disclosure.applied_deltas: []；disclosure.no_over_delivery: null；exit=2
```

```bash
# facts 变异演练（阈值边界）：从条目读取现值并改为 2，重跑 semantic-error，判决 small → bounded-max，引擎字节不变
rm -rf .specify/.tmp/quickstart/mutation && mkdir -p .specify/.tmp/quickstart/mutation/repo
cp -r tests/fixtures/mieb/layer/shared .specify/.tmp/quickstart/mutation/repo/shared
cp -r tests/fixtures/mieb/scenarios/semantic-error/evidence .specify/.tmp/quickstart/mutation/repo/evidence
# 在 repo/shared/declarations/facts/mieb-activation.yaml 中把 degree.bounded_max_at 改为 2（drill 脚本在测试内实现）
python3 .specify/scripts/python/mieb-assessment.py \
  --user-projection tests/fixtures/mieb/scenarios/semantic-error/user.json \
  --agent-projection tests/fixtures/mieb/scenarios/semantic-error/agent.json \
  --candidates tests/fixtures/mieb/scenarios/semantic-error/candidates.json \
  --repo .specify/.tmp/quickstart/mutation/repo --json
# 预期：verdict 变为 bounded-max（degree 2 >= 2），reason 仍 grounding-available；引擎源码未改
```
