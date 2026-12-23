# Research — 131-pre-action-structure-review（Phase 0 只读调研与实测）

**Stage**: plan（Phase 0）· **Date**: 2026-12-18 · **Stage base**: `e72e0f56a`（feature base `3ee961a17`，branch `131-pre-action-structure-review`）
**Scope**: 本文件是 plan 阶段的 dated 测量记录与设计输入，不是运行时保证。所有命令以仓库根（worktree 根）为相对基准、可复算；逐条原始输出汇总在 `test-evidence/research-measurements.txt`。
**Method**: 只读探针 + 受制裁临时根（`.specify/.tmp/`，用后即清）；未运行 pytest（plan 为文档型阶段，E3 `not-run-docs-only`，见 `test-evidence/plan.jsonl`）。

## Q1 — ai-harness 099 只读对照与本地适配裁决

**外部只读输入**（非运行时依赖，not a build/run dependency）：`/storage/project/cloud-native-ai/ai-harness/.ah/specs/099-pre-action-structure-review/`（requirements / plan / data-model / contracts ×4 / quickstart / research / feature-ref）与 `ai-harness` 三份运行时载体（2026-11-28 实测；2026-12-18 复测同值）：`shared/definitions/pre-action-structure-review-definitions.md` 306 行、`shared/declarations/facts/pre-action-structure-review.yaml` 105 行、`scripts/python/structure-review-check.py` 921 行。

**本地表面实测（M-03）**：`shared/definitions/subagent-definitions.md` 224 行，§ The Concurrency Obligation 起于 line 23，Pre-action assessment 段在 lines 33–40（段内粗体导语，非独立小节标题）；`shared/declarations/facts/` 五份并发 fact 为 58/62/35/33/71 行；`shared/guidelines/task-complexity-rubric.md` 19 行；`shared/guidelines/confirmation-gates.md` 149 行；`shared/definitions/flow-class-definitions.md` 294 行；`scripts/python/declaration_reader.py` 496 行；`scripts/python/script_interface_cli.py` 642 行；`scripts/python/concurrency-check.py` 1575 行；`scripts/python/sync-mirrors.py` 861 行。

**适配裁决（与 requirements § Overview / FR-002…FR-006 / FR-021 一致，不改标）**：

| 项 | ai-harness 099 | 本仓事实（实测） | 本特性落点 |
|----|----------------|------------------|------------|
| 前置门挂接 | `subagent-definitions.md` § Pre-action assessment / § The Concurrency Obligation | 同概念在位（lines 23 / 33–40），该文件属集成 owner（FR-021 字节未变） | 独立 owner 文档 + 纯指针挂接（CL-01）；不写反向指针 |
| 八 unit 字段次序 | 前六字段引自 `§ Partition declaration`；后两字段本特性加 | **无 `Partition declaration` 节**（实测） | 八字段表与顺序全归声明事实条目 `digest.unit_fields`，含义归新 owner 文档（A-06） |
| 不可分解映射「共享行」 | 前两行引 `§ Join, Merge and Failure · Condition-(iv)` | **无 `Condition-(iv)` 表**（实测） | 四行 `shape_serial_codes` 全归声明事实条目；总形态优先级归新 owner 文档；`serial-reason.yaml` 六码词表按指针引用、不扩展 |
| MIEB activation | 引 `mieb-definitions.md` / `mieb-activation.yaml` | `mieb`/`MIEB` 0 命中（M-04） | 不点名任何不存在的 MIEB 路径/owner；零依赖；未来落地只按路径互引独立读数（FR-004） |
| 常驻指令层 | 新 ambient 小节（C-06） | 模板无 Concurrency Obligation 小节；live 42,942 B vs 43,008 B（余 66 B）；H2 44/43 被钉（M-08） | 不新增小节/不改生成器；可达性沿既有指针路径（FR-005） |
| 引擎 / 声明层路径 | `.ah/scripts/python/...`、`.ah/shared/...` | 本仓源为 `scripts/python/...`、`shared/...`，镜像 `.specify/...` | 本仓命名空间、无 `ah-` 前缀；镜像经 `sync-mirrors.py` 生成 |
| 结论 | — | — | 概念与判据按 099 语义移植；接口与值域以本规格 Clarifications（CL-01…CL-09）为准；任何漂移在 implement 报告而不吸收 |

**非运行时依赖声明**：ai-harness 仅作 dated 设计输入；本特性交付物（owner 文档、fact、引擎、测试、fixtures、registry）不得以 ai-harness 路径为构建/运行/测试依赖。

## Q2 — 声明读取层、注册面与既有守卫碰撞

- **读取层**：`scripts/python/declaration_reader.py`（496 行）— `load_fact(repo, slug)` 返回 `{"path", "body", "stem"}`（`body` 为 parse_subset 的映射）；`parse_subset` 即 block-subset/v1（块映射 / 块序列 / 标量 / 两空格缩进；禁止 flow collection、anchor/alias、显式 tag、块标量）。
- **探针 M-05**：把 ai-harness 099 的 fact 样本经本仓 `parse_subset` 解析 → `parse=ok`、`fact=pre-action-structure-review`、`kind=mapping`、statement 八键齐全；`structure_classes` 次序 `must-not-decompose, trivial, decomposable, standard`；`unit_count_ceiling` 原样读出 `'4'`、`margin` `'0.25'`（子集标量以字符串返回，引擎负责数值校验/转换）；`shape_serial_codes` 四行键序；三条分离义务 token；`degradation_reasons` 10 项；`structure_block.fields` 9 项；`digest.unit_fields` 八字段顺序。→ 本特性 fact 条目按同形书写即满足 block-subset/v1（EP-002 verified）。
- **注册面**：`shared/declarations/contract.yaml`（110 行）— 093 块以追加式平铺键注册（`concurrency-class: ...` 等八键），105/110 沿用同形（`runtime-store-layout`、四条 `context-*`）。本特性在末尾追加 `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`（既有键零改动；键含连字符，不会命中既有 `^([a-z_]+):` 的 `top_level[-1] == "registered_facts"` 断言，因为该正则不匹配连字符键）。
- **既有守卫碰撞（Fact Impact Sweep affected #1）**：`tests/contract/test_declaration_facts.py:463-466` 断言 `set(contract) - PRE_EXISTING_CONTRACT_KEYS == {"registered_facts"} | POST_094_FACT_KEYS | POST_105_FACT_KEYS | POST_110_FACT_KEYS`（精确键集）。新平铺键必然打破它 → 按 FR-025(e) / CL-07 作**仅加性**扩展 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 并入并集，不削弱任何既有断言。
- **不碰撞的扫描守卫**：`tests/contract/test_concurrency_declarations.py:104` 遍历 `facts_dir.glob("*.yaml")`、`:191` 断言 `_judge_registration(REPO_ROOT) == []`——新 fact 只需 parse 通过、stem == `fact:`、可经 `load_fact` 解析（本设计满足；contract 行也在位）→ `coincidental`。`tests/contract/test_context_management_declarations.py:138` 只做 pre-existing 键的子集检查 → `coincidental`。
- **`not_evaluated` 字面量**：按 CL-02 补充裁定，不在新 fact 声明；从 `effective-concurrency.yaml` 的 `statement.not_evaluated_literal`（`LITERAL_FACT_SLUG = "effective-concurrency"`）读。

## Q3 — 判定引擎接口与复用 helpers

- **helpers 在位（M-03）**：`scripts/python/script_interface_cli.py` 642 行，提供 `configure_parser(parser, effects=…, codes=…)`（给 argparse parser 追加 `side-effects:` / `exit-codes:` 两标签）、`guard_argv(argv, declared=…)`（`--version` 退出 0、未声明选项在主动作前非零退出、`--help` 留给 parser）、`VersionAction`（单行 `<script-name> <version>` 退出 0）。
- **引擎骨架（移植自 099）**：单动作（无子命令、无位置参数）；声明选项恰为 `("--record", "--repo", "--json")`；`--record` 必填（argparse required）；`--repo` 缺省 `declaration_reader.find_repo()`；`--json` 选择机器面。退出码 0/1/2；JSON 键 `record / decision / reason / findings / class / class_evidence / units / graph_digest / concurrency / degree`（`sort_keys=True, indent=2, ensure_ascii=False`）；人读面逐行渲染同名字段；协议/位置常量（`FACT_SLUG`、`FACT_KIND`、`LITERAL_FACT_SLUG`、`DIGEST_ALGORITHM`、`DIGEST_CANONICALIZATION`、降级理由位置 0–9 与 `MIN_DEGRADATION_REASONS=10`、`CLASS_DOMAIN_SIZE=4` / 位置 0 非可分解与 2 多单元、块五必填与字段角色名、单元/粒度/拒绝行字段名、`FALLBACK_FACTS_REASONS`）由声明守卫钉住、不构成域副本。
- **既有并发引擎不触**：`concurrency-check.py`（1575 行）`ACTIONS = ("classify","serial-reason","reading","coverage","capability")` 五动作保持；`reading` 动作只读其具名顶层键（`requested` / `effective` / `effective_reason` / `pattern` / `units` / `remaining_budget`），不检查额外顶层键。
- **探针 M-06**：在受制裁临时根构造一份 reading record（含 `requested` / `units` / `effective` / `effective_reason` 与附加 `evidence.structure` 块），运行 `python3 scripts/python/concurrency-check.py reading --repo . --record <fixture> --json-out <out>` → rc 0、`decision=pass`、`findings=0`；探针目录已删除。→ 集成接缝（A-05 / EP-003）成立。

## Q4 — 双身份镜像与基线漂移

- **`sync-mirrors.py --check` 实测（M-02）**：rc 0；`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540）、`skills/internal/ == .specify/skills/internal/`（163）、`agents/ == .specify/agents/templates/`（20）、`scripts/ == .specify/scripts/`（141）、`shared/ == .specify/shared/`（140）全部 byte-identical；六条 projected（bash-version-guard ×3、python-version-bridge ×3）ok；per-tool command copies ok。
- **本特性触达的镜像对**：`shared → .specify/shared`（`definitions/pre-action-structure-review-definitions.md`、`declarations/facts/pre-action-structure-review.yaml`、`declarations/contract.yaml`）与 `scripts → .specify/scripts`（`python/structure-review-check.py`）。
- **写前漂移基线**：本次检查零漂移；判据写作「本 spec 触及的镜像对无 NEW drift + `cmp` 逐字节一致」，不写绝对通过断言。镜像绝不手改，`--write` 投影；`--only shared/... --only scripts/...` 可限域。

## Q5 — 边界复核（MIEB / 常驻指令层 / flow-class / confirmation gates）

- **MIEB**：`git grep -i -l mieb -- shared scripts skills templates tests src .specify/shared .specify/scripts .specify/instructions.md .specify/constitution.md` → rc=1（零命中）。
- **缺口基线**：`git grep -i -l -e 'structure-review' -e 'pre-action-structure' -- shared scripts skills templates tests src .specify/shared .specify/scripts` → rc=1（零命中）。
- **常驻指令层（M-08）**：`.specify/instructions.md` 42,942 B、`templates/instructions-template.md` 39,104 B；`scripts/bash/generate-instructions.sh:131` `INSTRUCTIONS_BUDGET_BYTES=43008`（余 66 B）；`grep -c '^## '` live 44 / template 43；两文件均无 `Concurrency Obligation` 小节（grep rc=1）。
- **flow-class 轴**：`shared/definitions/flow-class-definitions.md` 294 行在位，本特性不改写、不重定义。
- **确认门控**：`shared/guidelines/confirmation-gates.md` 149 行在位，本特性不新增门/豁免/判据（FR-022）。

## Q6 — 测试面读数与 Fact Impact Sweep 摘要

- `tests/`（`--include=*.py`）对候选事实模式的完整扫描记录见 `plan.md` § Fact Impact Sweep：`pre-action-structure` / `structure-review` / `structure-review-check` / `structure_review` / `POST_131` / `must-not-decompose` / `beyond-unit-ceiling` / `shape_serial_codes` / `coordination_cost` / `structure_classes` / `degradation_reasons` / `graph_digest` / `deciding_shape` 全部零命中。
- **唯一 `affected`**：`tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`（当前钉值行 463–466；同文件 `POST_*_FACT_KEYS` 定义区 51–76）。
- **`coincidental`**：`tests/contract/test_concurrency_declarations.py:104,191`（动态遍历 facts 目录）；`tests/contract/test_context_management_declarations.py:66,138`（子集键断言）；`tests/contract/test_registry_completeness.py:50-51`（`Total Features` == 行数：131 行已存在且本次只改状态列，计数保持 124）。
- **既有并发守卫在位**：`tests/contract/test_concurrency_units.py` 439 行、`tests/unit/test_concurrency_check_engine.py` 310 行、`tests/contract/test_concurrency_declarations.py` 413 行；`tests/contract/` 共 443 个测试模块。
- **`test_declaration_facts.py` 阈值守卫无涉**：`THRESHOLD_SCAN_SURFACES` 只含 `scripts/python/goal-utils.py`、`skills/external/sdd-loop-driver`、`templates/commands`，本特性新文件不在扫描面。

## Q7 — Inherited Blockers 三源抽取（实测）

**依赖集声明**（requirements § Related Feature 的候选，7 个）：`093` / `060` / `064` / `070` / `094` / `095` / `122`；声明文件块只列 `## Deferred` 详情与 `verification.md` 载体。

- 七份详情均**无 `## Deferred` 节**。
- `verification.md` 非 `pass` 状态行（`SC-NNN_status=blocked|deferred|partial`）与 `deferred_tasks=` 抽取：`093:SC-006_status`（blocked）、`093:SC-007_status`（partial）、`093:SC-010_status`（partial）、`094:SC-001_status`（partial）、`094:SC-010_status`（partial）、`122:deferred_tasks`（`deferred_tasks=T051`）。共 **6 行**；`060` / `064` / `070` / `095` 零行。
- 处置：6 行皆为依赖特性**自身的验收状态**（`093` 的 SC-006 真实并发运行未发生、SC-007/SC-010 支持路径读数未全绿；`094` 的 SC-001/SC-010 以 R2 重划与历史红集为据；`122` 的全量比较被移入驱动 closure 槽位），均不构成本特性的前提或输入 → 全部 `not-applicable`（详见 `plan.md` § Inherited Blockers）。

## Q8 — 计划阶段确定性门与格式约束（实测）

- `pre-analyze-check.py --stage plan`：读取 `requirements.md` + `plan.md`；强制 `## Execution Premises`（EP 行 `Status` ∈ verified/unverified/falsified）、`## Inherited Blockers`（`**Dependency artifacts (declared, never implied)**` 块或 `Dependency set: none`）、`## Success Criteria Acceptance Coverage`（每 SC 一行，`Acceptance scenario` 须为 `US<n> 场景 <m>` 定位符且 `US<n>` 存在，或按顺序的 Given/When/Then）；`contracts/` 在 plan/tasks 阶段扫描 clause-form（`- **C-NN** ...` 可提取）。`missing-path` 对尚未落盘的 implement 交付路径为 advisory（非阻塞）。
- `validate-decision-tensions.py --spec <spec-dir> --json`：校验 Decision Tensions 六字段/极点/记录形态/`expected_sacrifice` 绑定已声明 SC。
- `decomposition-check.py --mode plan --requirements .specify/specs/131-pre-action-structure-review/requirements.md`；`overlap-check.py --spec-dir .specify/specs/131-pre-action-structure-review --repo .`；`validate-requirements.py` 复跑读数（requirements 本阶段未改：status ok，0 error / 0 warning，425 行 / 35 definition rows / 4 shared strings）。
- E3 测试预算：`targeted-set-v1` with `stage_base=e72e0f56a`；plan 为文档型阶段，无执行面变更 → `status=not-run-docs-only`（六字段行，`test-evidence/plan.jsonl`）。

## Measurements（dated 2026-12-18）

| ID | Measurement | Command (repo-root-relative) | Reading |
|----|-------------|------------------------------|---------|
| M-01 | Stage/base 身份 | `git rev-parse HEAD`; `git log -1 --format='%H %cs' HEAD` | `e72e0f56a171acc4bfdaa9b9359febe966c1cd1f` / `2026-12-18`；feature base `3ee961a17`；worktree 仅 `plan.md` 未跟踪（本阶段 scaffold） |
| M-02 | 镜像零漂移基线 | `python3 .specify/scripts/python/sync-mirrors.py --check` | rc 0；模板 23 / external 540 / internal 163 / agents 20 / scripts 141 / shared 140 byte-identical；projected ×6 ok |
| M-03 | 关键表面行数 | `wc -l shared/definitions/subagent-definitions.md shared/declarations/facts/{concurrency-class,serial-reason,effective-concurrency,concurrency-slot-and-reserve,concurrency-contract}.yaml shared/guidelines/task-complexity-rubric.md shared/guidelines/confirmation-gates.md shared/definitions/flow-class-definitions.md scripts/python/declaration_reader.py scripts/python/script_interface_cli.py scripts/python/concurrency-check.py scripts/python/sync-mirrors.py` | 224 / 58,62,35,33,71 / 19 / 149 / 294 / 496 / 642 / 1575 / 861 |
| M-04 | 缺口与 MIEB 零命中 | `git grep -i -l mieb -- shared scripts skills templates tests src .specify/shared .specify/scripts .specify/instructions.md .specify/constitution.md`; `git grep -i -l -e 'structure-review' -e 'pre-action-structure' -- shared scripts skills templates tests src .specify/shared .specify/scripts` | 两命令 rc=1（零命中） |
| M-05 | 声明子集探针（EP-002） | `parse_subset`（`scripts/python/declaration_reader.py`）读 ai-harness 099 fact 样本 | parse=ok；八 statement 键；classes 次序匹配；ceiling `'4'`、margin `'0.25'`；shape 键 4；obligations 3；degradation 10；block fields 9；unit_fields 8 |
| M-06 | 既有 reading 加块探针（EP-003） | `python3 scripts/python/concurrency-check.py reading --repo . --record .specify/.tmp/probe-131/reading.yaml --json-out .specify/.tmp/probe-131/out.json`（探针文件已删） | rc 0；decision=pass；findings=0 |
| M-07 | 既有守卫钉值面 | `git grep -n 'POST_094_FACT_KEYS\|POST_105_FACT_KEYS\|POST_110_FACT_KEYS' -- tests/`; `git grep -n 'PRE_EXISTING_CONTRACT_KEYS' -- tests/`; `git grep -n 'facts_dir.glob' -- tests/` | affected：`tests/contract/test_declaration_facts.py:463-466`；coincidental：`test_concurrency_declarations.py:104`、`test_context_management_declarations.py:138`；`test_registry_completeness.py:50-51` |
| M-08 | 常驻指令层边界 | `wc -c .specify/instructions.md templates/instructions-template.md`; `grep -c '^## ' …`; `grep -n 'INSTRUCTIONS_BUDGET_BYTES=' scripts/bash/generate-instructions.sh`; `grep -n 'Concurrency Obligation' …` | 42,942 / 39,104 B；H2 44 / 43；`INSTRUCTIONS_BUDGET_BYTES=43008`（余 66 B）；无 Concurrency Obligation 节（rc=1） |
| M-09 | Inherited Blockers 抽取 | `grep -nE '^SC-[0-9]{3}_status=(blocked\|deferred\|partial)\|^deferred_tasks=.+' .specify/specs/{093,060,064,070,094,095,122}-*/verification.md`; `grep -n '^## Deferred' .specify/features/{093,060,064,070,094,095,122}-*.md` | 6 行（093×3、094×2、122×1）；零 `## Deferred` |
| M-10 | ai-harness 099 参照行数（只读） | `wc -l /storage/project/cloud-native-ai/ai-harness/shared/definitions/pre-action-structure-review-definitions.md …facts/pre-action-structure-review.yaml …scripts/python/structure-review-check.py` | 306 / 105 / 921（与 2026-11-28 同值）；`contracts/` 4 份在位 |
| M-11 | 现有测试面尺寸 | `wc -l tests/contract/test_concurrency_units.py tests/unit/test_concurrency_check_engine.py tests/contract/test_concurrency_declarations.py tests/contract/test_declaration_facts.py`; `ls tests/contract/ \| grep -c '^test_'` | 439 / 310 / 413 / 503；443 个测试模块 |
| M-12 | requirements 校验基线 | `python3 .specify/scripts/python/validate-requirements.py .specify/specs/131-pre-action-structure-review/requirements.md` | status ok；0 error / 0 warning；425 行 / 35 definition rows / 4 shared strings（本阶段 requirements 未改，复跑同值） |
