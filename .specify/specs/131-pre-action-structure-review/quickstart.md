# Quickstart — 131-pre-action-structure-review

**Stage**: plan（Phase 1）· **Date**: 2026-12-18
**读者**: 需要验证「行动前结构审视」能力落点、判断面行为或按场景复跑验收的维护者与评审者。

> **执行验证声明（execution-verify）**：本文件写于 plan 阶段——引擎、声明 fact 条目与五守卫模块均为 implement 阶段交付物，此时尚未落盘。下列每个可执行命令示例都**逐例**标注其前提（premise）与钉住它的契约测试（route (b)：由具名契约测试断言示例的有效性）；不带命令的场景是行为推演。未列前提的命令不得视为已执行。

## S-1 — 一次请求的完整流程推演（无命令）

1. 请求到达（人类会话或自动面：派发消息 / 定时任务 / webhook），session-holding agent 的**一次性前置评估**先运行（既有 Concurrency Obligation 的 Pre-action assessment 段，按指针）。
2. 门内证据读取（非真实动作）：既有载体能力探针（`concurrency-check.py capability`）→ 无合法载体信号。
3. 结构面分类并准入（同一评估、同一 run 身份）：
   - 落入 `trivial` / `standard` → 恰 1 unit + 既有 factual `single-unit`；
   - 两个及以上候选通过粒度界 → `decomposable`，产出八字段 unit 图与 digest；
   - 非可分解信号（single-writer → fixed-order → atomic-acceptance → no-legal-carrier 优先级）→ `must-not-decompose` + `deciding_shape` + 映射码；
   - 事实条目缺失/不可读/越域或输入不完整 → `not_evaluated` + `degradation_reason`，按恰 1 个串行 unit 继续。
4. 结果写入同一既有 concurrency reading record（`*.reading.yaml`）的 `evidence.structure` 块；无第二记录/存储/缓存。
5. 无实质变化重入 → 不写第二记录；同一记录内回基线 → `supersession`（`superseded_graph_digest` + `change_reason` ∈ `scope-change` / `admitted-units-change`）。
6. 判定面读该记录 → 渲染四可观察量（class + 证据、graph digest、既有并发三元组、粒度理由与拒绝）。

## S-2 — 四 seeded 验收场景（行为 + 命令）

每个场景的机器可判结果（class / units 计数 / digest / refusal / mapped serial code / exit status）由 `tests/fixtures/structure-review/scenarios/<case>/expected.json` 载明，并由 `tests/contract/test_structure_review_scenarios.py` 的 `assert_judgement(case, expected)` 断言；翻转腿用同一 helper 翻转一个期望字段并断言 `pytest.raises(AssertionError)`（契约 C-22 / C-23）。

| 场景 | 输入 | 期望（见 expected.json） |
|------|------|--------------------------|
| `typo-fix` | trivial 级单改动 | class `trivial`、1 unit、`effective_reason=single-unit`、exit 0 |
| `multi-artifact` | 两件互不相交的可独立验证制品 | class `decomposable`、≥2 unit（八字段齐、写域不相交、verifier 相异）、digest 等于规范重算、exit 0 |
| `atomic-acceptance` | 只能整体验收的请求 | class `must-not-decompose`、`deciding_shape=atomic-acceptance`、1 unit、`effective_reason=single-unit`、exit 0 |
| `over-split` | 过度拆分提议 | 每条拒绝具声明理由 + 证据、准入数 ≤ ceiling、合并后 unit 成立、exit 0；另含 `ceiling-two` 与 `reordered` 两腿 |

**示例 E-1（场景套件经唯一入口运行）**

```text
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py
```

- **前提**：`tests/contract/test_structure_review_scenarios.py` 与 `tests/fixtures/structure-review/{records,mutations,scenarios}/**` 已在 implement 落盘（契约 C-21）；`scripts/bash/run-tests.sh` 为唯一测试入口。
- **钉住测试**：`tests/contract/test_structure_review_scenarios.py`（预期 exit 0 与逐场景断言由该模块自己断言；本 plan 阶段未运行）。

## S-3 — 判定面调用（逐例前提 + 钉住测试）

**示例 E-2（机器面 JSON 判定）**

```text
python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --repo . --json
```

- **前提**：引擎 `scripts/python/structure-review-check.py` 已落盘（契约 C-08/C-09）；记录 fixture `conforming-decomposable.reading.yaml` 已落盘（契约 C-21）；声明 fact 条目已落盘并被 `shared/declarations/contract.yaml` 注册（契约 C-02/C-03）。
- **期望**：stdout 为 JSON 对象（键 `record/decision/reason/findings/class/class_evidence/units/graph_digest/concurrency/degree`），`decision=pass`，退出 0。
- **钉住测试**：`tests/contract/test_structure_review_judgement.py`（JSON 键集/排序/退出码）；`tests/contract/test_structure_review_scenarios.py`（场景读数）。

**示例 E-3（人读面 + 确定性：同输入两次调用逐字节相同）**

```text
python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --repo .
```

- **前提**：同 E-2；人读面逐行渲染同名字段（契约 C-11）。
- **钉住测试**：`tests/contract/test_structure_review_readonly.py`（两次调用 stdout 字节相同、树快照零写入）。

**示例 E-4（输入错误：缺块记录）**

```text
python3 scripts/python/structure-review-check.py --record tests/fixtures/structure-review/records/missing-block.reading.yaml --repo . --json
```

- **前提**：同上；fixture 的 `evidence` 下无 `structure` 块；引擎按 `block-missing` 输入错误退出 2（契约 C-10/C-14/C-15）。
- **钉住测试**：`tests/contract/test_structure_review_judgement.py`、`tests/contract/test_structure_review_scenarios.py`（`missing-block` 支撑腿）。

**示例 E-5（CLI 契约应答）**

```text
python3 scripts/python/structure-review-check.py --version
python3 scripts/python/structure-review-check.py --help
python3 scripts/python/structure-review-check.py --bogus
```

- **前提**：`script_interface_cli.py` 的 `VersionAction` / `configure_parser` / `guard_argv` 在位（`research.md` M-03）；`--version` 单行 `<script-name> <version>` 退出 0；`-h/--help` 退出 0 且零副作用；未声明选项 `--bogus` 在主动作前非零退出（2）（契约 C-09）。
- **钉住测试**：`tests/contract/test_structure_review_judgement.py`（CLI 契约）；`tests/contract/test_script_interface_contract.py` 继续按既有面校验（不新增表项）。

**示例 E-6（既有 reading 判定零感知）**

```text
python3 scripts/python/concurrency-check.py reading --repo . --record tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml --json-out .specify/.tmp/reading-out.json
```

- **前提**：记录 fixture 携带 `evidence.structure` 附加块与既有顶层三元组/units；`concurrency-check.py` 的 `reading` 动作只读其具名顶层键（探针实测 `decision=pass`、`findings=0`、rc 0，见 `research.md` M-06）；`--json-out` 写点落在受制裁临时根（用后清理）。
- **钉住测试**：`tests/contract/test_structure_review_readonly.py`（加块前后既有判定结果一致、五动作面未变）。
- **清理**：删除 `.specify/.tmp/reading-out.json`（受制裁临时根内，可逆清理）。

## S-4 — 双身份与边界核验（命令；plan 阶段已实测其一）

**示例 E-7（镜像零漂移）**

```text
python3 .specify/scripts/python/sync-mirrors.py --check
```

- **前提**：四份镜像由 `sync-mirrors.py --write` 生成后检查（契约 C-06）；写前基线 rc 0 已在 plan 阶段实测（`research.md` M-02），判据为「无 NEW drift」。
- **钉住测试**：`tests/contract/test_structure_review_declarations.py`（源/镜像 `read_bytes()` 相等）、`tests/contract/test_structure_review_owner.py`（集成 owner 两树字节一致）。

**示例 E-8（集成 owner 相对实现入口基线字节未变）**

```text
git diff --exit-code <implement-entry-baseline> -- shared/definitions/subagent-definitions.md shared/declarations/facts/concurrency-class.yaml shared/declarations/facts/serial-reason.yaml shared/declarations/facts/effective-concurrency.yaml shared/declarations/facts/concurrency-slot-and-reserve.yaml shared/declarations/facts/concurrency-contract.yaml shared/guidelines/task-complexity-rubric.md shared/guidelines/confirmation-gates.md shared/definitions/flow-class-definitions.md
```

- **前提**：`<implement-entry-baseline>` = implement 阶段入口 `git rev-parse HEAD`（plan 阶段记录，见 `plan.md`）；同一核验覆盖 `.specify/` 镜像副本与常驻指令层三文件（契约 C-04/C-05）。
- **钉住测试**：`tests/contract/test_structure_review_owner.py`（字节比较或 `git cat-file blob` 对照）。

**示例 E-9（变更集封闭）**

```text
git diff --name-only <implement-entry-baseline>..HEAD
```

- **前提**：implement 变更集 ⊆ `plan.md` § Expected Artifact Set（契约 C-24）；允许差异集之外与基线逐字节一致。
- **钉住测试**：`tests/contract/test_structure_review_owner.py` / `tests/contract/test_structure_review_declarations.py`（目标集相关断言）与 review 侧派生规则。
