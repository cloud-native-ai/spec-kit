# Feature Detail: Pre-Action Structure Review（行动前结构审视）

**Feature ID**: 131
**Name**: Pre-Action Structure Review（行动前结构审视）
**Description**: 从 ai-harness 099/104 移植行动前结构审视（缺口 G2）到 spec-kit：新增 owner 定义（`shared/definitions/pre-action-structure-review-definitions.md`）、声明事实条目（`shared/declarations/facts/pre-action-structure-review.yaml`）与只读确定性判定引擎（`scripts/python/structure-review-check.py`）；把结构面就地接入既有 Concurrency Obligation 一次性前置评估与 concurrency reading record（同一触发、同一 run 身份、同一读数记录、`evidence.structure` 块、零第二存储）；交付可判定的四类结构分类、显式 superagent↔subagent 执行图、粒度界（粒度下限 / 协调成本测试 / 单元数上限）、不可分解路径（既有封闭 serial-reason 词表）、显式降级、只读判定面与四项 seeded 验收场景；MIEB 缺失与常驻指令层不新增小节具名划界。
**Status**: Planned
**Created**: 2026-12-18
**Last Updated**: 2026-12-18（requirements 落盘：FR-001…FR-025 / SC-001…SC-010 / A-01…A-17 / RS-001…RS-010 / EP-001…EP-006；门读数与 E3 not-run-docs-only；stage_base=3ee961a17；clarify Mode A：9 条 Q→A + § Clarified Declared Value Domains + FR/SC/Assumptions 同步修订）；2026-12-18（plan 落盘：plan / research / data-model / contracts 4 份 24 条款 / quickstart / feature-ref；状态 Draft → Planned；Decision Tensions T-001…T-003；Fact Impact Sweep affected 1；pre-analyze --stage plan pass；validate-decision-tensions ok；overlap-check clear；E3 not-run-docs-only）；2026-12-18（tasks 落盘：tasks.md 38 任务行 / 9 相位；Tests Mode ON（宪法 IV）；C-01…C-24 各恰认领一次 24/24；FR 25/25；validate-tasks PASS 0 error / 0 warning；decomposition --mode tasks proceed（fr=25 / task=38）；pre-analyze --stage tasks pass（0 error / 304 预期 advisory）；account-clause-coverage status ok（claimed 24、FR 25/25、uncovered beyond baseline 0）；coverage-baseline.txt 冻结 787 行；E3 not-run-docs-only（stage_base=9240aa129））

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 131（Pre-Action Structure Review（行动前结构审视））的功能范围、当前状态、移植裁决与交付面的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 131（Pre-Action Structure Review（行动前结构审视））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `131-pre-action-structure-review` (2026-12-18, per the dispatch brief's fixed identity). Motivation: the 2026-12-17 spec-kit ↔ ai-harness reconciliation gap G2 — ai-harness already delivers Pre-Action Structure Review (spec 099 / Feature 104) with a definitions owner, a declared facts entry and a read-only `structure-review-check.py`, while this repository has zero textual hits for `pre-action-structure` / `structure-review`.

The feature ports the capability into the spec-kit namespace (`.specify/`, no `ah-` prefix) under explicit per-item adjudication: full port for the owner definition, declared facts entry, read-only deterministic engine, classification, execution graph, degree bound, non-decomposable mapping, reading block, degradation and seeded scenarios; partial port (local adaptation) for the anchor into the existing `shared/definitions/subagent-definitions.md` § The Concurrency Obligation (its Pre-action assessment paragraph), the unit-field vocabulary and shape→serial-code mapping owned here because this repo has no `Partition declaration` / `Condition-(iv)` sections, and pointer-only integration to the five concurrency facts and the existing concurrency reading record (`evidence.structure` additive block; the existing `concurrency-check.py reading` judge stays unchanged); scope boundaries for MIEB (absent in this repository — no dependency, no invented owner) and the ambient instructions layer (no new section — measured 42,942 B against a 43,008 B budget and pinned section counts). No second mechanism, store, registry or metric is added.

## Latest Review

Requirements 阶段（2026-12-18，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字承载派发简报 §1.1 的用户授权原文与确认选择行（Commission Fidelity XXV；FR-001、SC-010）；逐字符比对记录见 `test-evidence/verbatim-check.txt`。
- **移植裁决（全部移植 / 部分移植 / 划界）**：§ Overview 裁决表逐项具名——核心全部移植并按本仓命名空间适配；集成按本仓 owner 现状部分移植（`§ The Concurrency Obligation` 的 Pre-action assessment 段为挂接点；本仓无 `Partition declaration` 节与 `Condition-(iv)` 表 → 八字段与 shape→code 映射归本特性事实条目 / owner 文档，既有 serial-reason 词表不扩展）；MIEB 缺失与常驻指令层不新增小节划界记录（FR-002…FR-005、A-02、A-06…A-08）。
- **统一前置门与一次性规则（US1）**：结构面即既有一次性前置评估的结构面（同触发、同 run 身份、同读数记录）；载体能力探针先读、结构面分类准入、既有并发条件判定；无第二评估/触发/记录/存储/度量/门；重入无实质变化不写第二记录，实质变化同记录回基线并具名 superseded digest 与 change-reason token（FR-006、FR-007、FR-009、SC-003）。
- **可判定分类与形态约束（US1）**：封闭四类 [[STR-001]]–[[STR-004]]、每类可判定判据与证据、总优先级（must-not-decompose → trivial → decomposable → standard）、trivial 反碎片化优先、不可判定回落 standard、越域降级；任务复杂度 rubric 按指针引用（FR-008、SC-002）。
- **显式执行图（US2）**：八字段 unit 词表（归 `digest.unit_fields`）、carrier 取既有三执行模式、verifier 独立于 executor、声明顺序即合并顺序、join 点、确定性合并、三条图良构不变量；执行规则按指针引用既有并发义务（FR-010、FR-011、SC-004）。
- **粒度界（US3）**：粒度下限、可判定协调成本测试（具名轴 + margin 或封闭分离义务 token + 证据形态）、单元数上限（≥2 整数、评估时读取、独立于运行期 slot 上限、超上限按提议顺序截取前 ceiling 并拒绝其余）、封闭拒绝理由集（FR-012…FR-015、SC-005）。
- **不可分解路径（US4）**：四形态映射既有词表六码（single-writer → `write-conflict`；fixed-order → `dependency-edge`；atomic-acceptance → `single-unit`；no-legal-carrier → `host-no-parallel` / `mechanism-not-yet-landed` 由探针条件决定）；总形态优先级与 `deciding_shape`；词表不扩展（FR-016、SC-006）。
- **只读读数与降级（US5）**：结构读区块骑既有 reading record 的 `evidence.structure`（封闭字段集 + 条件字段），四可观察量（class+证据 / graph digest / 既有并发三元组 / 粒度理由与拒绝）；`not_evaluated` 降级与封闭降级理由；只读确定性判定面、退出码 0/1/2、脚本接口契约；引擎经 `declaration_reader.py` 读单一事实条目（FR-017…FR-020、SC-007）。
- **边界、集成与验收（US6）**：集成 owner 两树字节一致且零复述；flow-class 轴不动；确认门控权威；双身份镜像由 `sync-mirrors.py` 生成；四项 seeded 场景经唯一入口可跑且可证 seeded-red；implement 变更集有界（FR-021…FR-025、SC-008…SC-010）。

门读数：`validate-requirements.py` status ok（0 error / 0 warning；395 行 / 35 definition rows / 4 shared strings；七项检查全 pass）；`flow-class-check.py --action lookup --unit-id "spec:131-pre-action-structure-review"` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements --repo . --spec-dir .specify/specs/131-pre-action-structure-review` decision=pass（0 error / 17 预期 missing-path advisory——均为尚未落盘的 owner 定义、声明 fact、其镜像与特性详情路径；特性详情落盘后复跑下降）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`，stage_base=`3ee961a17`）。

Clarify 阶段（2026-12-18，Mode A，无人值守自裁决）：9 条 Q→A 追写至 `requirements.md` § Clarifications（`### Session 2026-12-18`）并同步修订 FR/SC/Assumptions/Q-01，新增 § Clarified Declared Value Domains。裁决摘要：FR-006 读法 = 独立 owner 文档成文 + 纯指针挂接（`shared/definitions/subagent-definitions.md` 两树字节未变，FR-021 不缩窄）；声明 fact 值域固定（`structure_classes` 顺序 `must-not-decompose`→`trivial`→`decomposable`→`standard`；`coordination_cost` 轴域/margin 0.25/unit fraction/三条分离义务；`unit_count_ceiling` 4；五拒绝理由；四行 shape→code 映射；九字段结构块 + 条件字段；digest sha256 + canonical-json-sorted-compact-per-unit-newline-joined + 八字段；十项降级理由；`contract.yaml` 追加注册行）；引擎 CLI `--record PATH [--repo PATH] [--json]`、退出码 0/1/2、JSON/人读两面输出 schema 与协议常量固定；记录写者/顶层 units 接缝/既有 reading 零感知/不重算口径固定；粒度界（margin 比较式、ceiling 绑定、拒绝行、类-形态、图良构、条件字段）判据固定；五守卫模块 + `tests/fixtures/structure-review/` 落点与 seeded-red 翻转腿形式固定；FR-025 目标集补 `shared/declarations/contract.yaml` 追加注册行、`tests/contract/test_declaration_facts.py` 加性允许键扩展、131 注册载体与四份生成镜像；绑定复扫保留 131（候选 093/060/064/070/094/095/122 不改绑）；MIEB 0 命中与常驻指令层边界（42,942 B / 43,008 B，余 66 B；H2 live 44 / template 43）复核成立。门读数：validate-requirements `status: ok` 0 error / 0 warning（425 行 / 35 definition rows / 4 shared strings）；pre-analyze `decision=pass` 0 error（40 条预期 missing-path advisory）；overlap-check `decision=clear`；`**Input**` 逐字原文不变；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`）。

Plan 阶段（2026-12-18，设计产物落盘）：

- **Phase 0 实测（`research.md` Q1–Q8 / M-01…M-12）**：ai-harness 099 三载体 306 / 105 / 921 行（只读对照）；本仓 `subagent-definitions.md` 224 行（§ The Concurrency Obligation line 23、Pre-action assessment lines 33–40，无 `Partition declaration` / `Condition-(iv)` 节）；五并发 fact 58/62/35/33/71 行；`declaration_reader.py` 496 行、`script_interface_cli.py` 642 行、`concurrency-check.py` 1575 行、`sync-mirrors.py` 861 行；`--check` rc 0（140 shared / 141 scripts byte-identical）；声明子集探针 parse ok（八 statement 键）；附加 `evidence.structure` 块探针 `reading` decision=pass findings=0 rc 0；MIEB / structure-review 零命中；instructions 42,942 B vs 43,008 B（余 66 B）、H2 44/43；Inherited Blockers 抽取 6 行全部 `not-applicable`。
- **设计 bundle**：`contracts/` 4 份 24 条款（C-01…C-24：owner-and-declarations / engine-and-cli / reading-and-degree / scenarios-and-guards）；`data-model.md` E-1…E-11 / I-01…I-13 / V-01…V-16；`quickstart.md` S-1…S-4（示例 E-1…E-9 逐例列前提 + 钉住测试）；`feature-ref.md`（交付根、FR→条款 25 行、SC→证据 10 行、镜像映射、跨特性边界、099 对照）。
- **关键裁决**：独立 owner 文档 + 纯指针挂接（CL-01）；声明 fact 八键值域固定（CL-02）；引擎 `--record PATH [--repo PATH] [--json]`、退出 0/1/2、九 finding 码 + `input-error`、协议/位置常量由声明守卫钉住（CL-03）；结构读区块 `evidence.structure` 与既有 reading 零感知、三元组只渲染不重算（CL-04）；粒度界精确判据（CL-05）；五守卫 + 夹具 48 文件 + 翻转腿（CL-06）；Expected Artifact Set `standard` 77 成员（CL-07）；绑定 131（CL-08）；MIEB 与指令层边界（CL-09）。
- **三条决策张力**：T-001 独立 owner + 纯指针挂接 vs 编辑集成 owner 加反向指针；T-002 `unit_count_ceiling` 独立声明（值 4）vs 从 slot-and-reserve 推导；T-003 digest 逐 unit 紧凑排序 JSON 换行拼接 sha256 vs 整体数组 JSON / Merkle。
- **Fact Impact Sweep**：`affected: 1`（`tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`，仅加性 `POST_131_FACT_KEYS` 扩展）；F-1…F-4 零命中；其余 `coincidental`。

Tasks 阶段（2026-12-18，任务清单落盘）：

- **结构**：`.specify/specs/131-pre-action-structure-review/tasks.md` — 38 任务行 / 9 相位（Setup / Foundational / US1…US4 P1 / US5…US6 P2 / Polish）；Tests Mode ON（宪法 Principle IV「Test-First & Contract-Driven Implementation」，doc-feature 形态：author-section → mirror-parity → guard-verify → refresh-verify）；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary（T011 红跑 + GATE-5）。
- **覆盖**：`Plan-Derived Coverage` 79 行（Expected Artifact Set 77 成员 + 1 affected-pinned-test 行 + 证据落点类一行）；FR Coverage 25/25；SC Coverage 10/10；`[green:]` 24 条款各恰认领一次（owner-and-declarations C-01…C-07 / engine-and-cli C-08…C-13 / reading-and-degree C-14…C-20 / scenarios-and-guards C-21…C-24），同契约内按条款序递增。
- **证据**：`.specify/specs/131-pre-action-structure-review/coverage-baseline.txt`（冻结 787 行；`--freeze` 排除本 spec）；`test-evidence/tasks-gates.txt` / `coverage-accounting.txt` / `tasks.jsonl` / `tasks-premises.txt` / `tasks-pre-analyze.json`。
- **门读数**：`validate-tasks.py` PASS（0 error / 0 warning）；`decomposition-check.py --mode tasks` proceed（fr_count=25 / task_count=38，ceiling 120/160）；`pre-analyze-check.py --stage tasks` decision=pass（0 error / 304 advisory：263 条预期 missing-path + 41 条既有 external-clause，均非 tasks.md 新引入的阻断项）；`account-clause-coverage.py` status ok（claimed clauses 24、FR 25/25、uncovered beyond baseline 0；唯一 warning 为既有 corpus 的 103 个 clause-unparsable 文件）；E3 `not-run-docs-only`（stage_base=`9240aa129`）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/131-pre-action-structure-review/requirements.md` — 25 FR / 10 SC / 17 assumptions / 10 RS rows / 6 EPs / 4 shared strings; Flow Class `execution`; the delegation originals preserved verbatim in `**Input**`.
2. Port adjudication (FR-002…FR-005, A-02, A-06…A-08): full port of the owner definition, facts entry, read-only engine, classification, graph, degree bound, non-decomposable mapping, reading block, degradation and seeded scenarios; local adaptation (no `ah-` prefix; local `§ The Concurrency Obligation` anchor; unit-field vocabulary and shape→code map owned here; existing serial-reason vocabulary untouched); boundaries for absent MIEB and no new ambient instructions section.
3. Unified gate and one-shot rule (FR-006, FR-007): structure face of the existing pre-action assessment — same trigger, run identity, reading record; no second assessment, trigger, record, store, metric or gate; re-baseline inside the one record.
4. Decidable classification and class→shape constraint (FR-008, FR-009): closed four-member class domain with named criteria, evidence lines, total precedence, anti-fragmentation trivial precedence, conservative standard fallback, out-of-domain degradation, rubric cited by pointer.
5. Explicit execution graph (FR-010, FR-011): eight declared unit fields, legal carrier from the existing three modes, independent verifier, declared order as merge order, join points, deterministic merge, three well-formedness invariants; execution rules by pointer.
6. Degree bound (FR-012…FR-015): granularity floor, decidable coordination-cost test (named axis + margin or closed separation-obligation token with evidence form), unit-count ceiling independent of the runtime slot bound, closed refusal-reason set.
7. Non-decomposable path and reading surface (FR-016…FR-020): existing closed serial-reason codes with declared evidence forms, total shape precedence, `deciding_shape`; structure block at `evidence.structure` with four observables and closed field set; explicit degradation; read-only deterministic judgement with exit taxonomy; stdlib-only engine reading the single facts entry through `declaration_reader.py`.
8. Boundaries, dual identity and seeded acceptance (FR-021…FR-025): integration owners byte-identical at both trees, flow-class axis untouched, confirmation gates authoritative, mirrors via `sync-mirrors.py`, four seeded scenarios through `scripts/bash/run-tests.sh` with seeded-red provability, bounded implement edit set.

## Planned Delivery

- **Expected artifact set**: `.specify/specs/131-pre-action-structure-review/plan.md` § `### Expected Artifact Set` — form `standard`
- **Fact impact sweep**: `.specify/specs/131-pre-action-structure-review/plan.md` § `## Fact Impact Sweep` — `affected: 1`

## Implementation Notes

待 implement 阶段补充。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/131-pre-action-structure-review.md
- Requirements: .specify/specs/131-pre-action-structure-review/requirements.md
- Quality Checklist: .specify/specs/131-pre-action-structure-review/checklists/requirements.md
- Evidence: .specify/specs/131-pre-action-structure-review/test-evidence/（flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / requirements.jsonl / clarify-gates.txt / clarify.jsonl / plan-gates.txt / plan.jsonl / research-measurements.txt / plan-audit.md / tasks-gates.txt / tasks.jsonl / tasks-premises.txt / tasks-pre-analyze.json / coverage-accounting.txt）
- Tasks: .specify/specs/131-pre-action-structure-review/tasks.md
- Coverage baseline: .specify/specs/131-pre-action-structure-review/coverage-baseline.txt

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-18 | requirements | Draft | 25 FR / 10 SC / 17 assumptions / 10 RS rows / 6 EPs；`validate-requirements.py` `status ok` 0 error / 0 warning（395 行 / 35 definition rows / 4 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 17 预期 missing-path advisory）；E3 `not-run-docs-only`（stage_base=3ee961a17）；Feature 131 注册为 Draft（Total Features 123 → 124） |
| 2026-12-18 | clarify | Draft | Mode A：9 条 Q→A 追写（Session 2026-12-18）；新增 § Clarified Declared Value Domains 固定全部机器读值域；FR-003/005/006/013/014/016/017/019/020/021/025、SC-002、A-03/04/17、Q-01 同步修订；绑定复扫保留 131；`validate-requirements.py` `status ok` 0/0（425 行 / 35 definition rows / 4 shared strings）；`pre-analyze-check --stage requirements` decision=pass（0 error / 40 预期 missing-path advisory）；`overlap-check` decision=clear；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`） |
| 2026-12-18 | plan | Planned | 设计产物落盘：`plan.md` / `research.md`（Q1–Q8 / M-01…M-12）/ `data-model.md`（E-1…E-11 / I-01…I-13 / V-01…V-16）/ `contracts/` 4 份 24 条款（C-01…C-24）/ `quickstart.md`（S-1…S-4）/ `feature-ref.md`；Expected Artifact Set `standard` 77 成员（含 FR-025 目标集、`test_declaration_facts.py` 仅加性 `POST_131_FACT_KEYS`、四镜像、五守卫 + 夹具 48 文件）；Fact Impact Sweep `affected: 1`；Decision Tensions T-001…T-003；`pre-analyze-check --stage plan` pass；`validate-decision-tensions` ok；`overlap-check` clear；E3 `not-run-docs-only`（`test-evidence/plan.jsonl`，stage_base=e72e0f56a）；同作者审计见 `test-evidence/plan-audit.md` |
| 2026-12-18 | tasks | Planned | `tasks.md` 落盘：38 任务行 / 9 相位（Setup / Foundational / US1…US4 P1 / US5…US6 P2 / Polish）；Tests Mode ON（宪法 IV）；`Plan-Derived Coverage` 79 行（EAS 77 成员 + 1 affected-pinned-test + 证据落点类）；FR 25/25 / SC 10/10；`[green:]` C-01…C-24 各恰认领一次 24/24；`validate-tasks.py` PASS 0 error / 0 warning；`decomposition-check --mode tasks` proceed（fr=25 / task=38）；`pre-analyze-check --stage tasks` pass（0 error / 304 预期 advisory）；`account-clause-coverage.py` status ok（claimed 24、FR 25/25、uncovered beyond baseline 0）；`coverage-baseline.txt` 冻结 787 行；E3 `not-run-docs-only`（`test-evidence/tasks.jsonl`，stage_base=9240aa129） |
