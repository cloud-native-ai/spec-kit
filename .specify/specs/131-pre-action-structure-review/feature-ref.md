# Feature Reference — 131-pre-action-structure-review

**Bound Feature**: Feature 131 Pre-Action Structure Review（行动前结构审视）
**Requirement Branch**: `131-pre-action-structure-review` · **Spec dir**: `.specify/specs/131-pre-action-structure-review/` · **Status at plan**: `Planned`
**Plan**: `.specify/specs/131-pre-action-structure-review/plan.md`（本文件的映射与指针以该 plan 及其设计 bundle 为准）

## Delivery Roots

| 交付根 | 角色 | 路径 |
|--------|------|------|
| 概念含义 owner | 含义唯一 owner（owner 定义） | `shared/definitions/pre-action-structure-review-definitions.md` |
| 机器读值域 owner | 声明事实条目（block-subset/v1） | `shared/declarations/facts/pre-action-structure-review.yaml` |
| 注册面 | 追加式平铺注册行 | `shared/declarations/contract.yaml`（末尾一行） |
| 只读判定引擎 | 确定性判定 + CLI | `scripts/python/structure-review-check.py` |
| 守卫（五模块） | 契约测试 | `tests/contract/test_structure_review_{owner,declarations,judgement,readonly,scenarios}.py` |
| 夹具树 | 判定/变异/场景 fixtures（48 文件） | `tests/fixtures/structure-review/{records,mutations,scenarios}/**` |
| 受钉既有测试 | 仅加性允许键扩展 | `tests/contract/test_declaration_facts.py`（`POST_131_FACT_KEYS`） |
| 生成镜像 ×4 | 运行时投影（不手改） | `.specify/shared/definitions/pre-action-structure-review-definitions.md`、`.specify/shared/declarations/facts/pre-action-structure-review.yaml`、`.specify/shared/declarations/contract.yaml`、`.specify/scripts/python/structure-review-check.py` |
| 生命周期载体 ×2 | 注册与状态 | `.specify/features/131-pre-action-structure-review.md`、`.specify/features.md`（仅 131 行） |

## FR → Contract Clause 映射

| FR | 主题 | 契约条款 |
|----|------|----------|
| FR-001 | `**Input**` 逐字承载委托原文 | C-07（C-07 承载 `**Input**` 逐字保留义务；requirements `**Input**` 既有，`test-evidence/verbatim-check.txt`） |
| FR-002 | 概念 owner 文档（所有权/含义/指针） | C-01 |
| FR-003 | 声明事实条目（八键值域；注册；先登记后消费；变异改判定） | C-02, C-03, C-08, C-13, C-23 |
| FR-004 | MIEB 缺失边界（零依赖、不虚构） | C-05 |
| FR-005 | 常驻指令层不新增小节（字节/节数/预算不变） | C-05 |
| FR-006 | 统一前置门（同一触发/run 身份/读数记录；指针挂接） | C-04, C-14 |
| FR-007 | 一次性规则（重入无第二记录；同记录回基线 supersession） | C-20 |
| FR-008 | 四类结构分类、判据、总优先级、保守回落、越域降级 | C-16 |
| FR-009 | 分类约束形态（1 / ≥2 / 映射形态；矛盾是缺陷） | C-16 |
| FR-010 | 显式执行图（八字段、顺序、join、合并、三良构不变量） | C-17 |
| FR-011 | 执行沿用既有并发义务（按指针，不新增规则） | C-17 |
| FR-012 | 粒度下限（独立可验证；失败合并 + 声明理由） | C-18, C-23 |
| FR-013 | 可判定协调成本测试（轴形态或分离义务形态；margin 比较式） | C-18 |
| FR-014 | 单元数上限（≥2 整数、独立声明、超限拒绝并合并、判定 `unit-count-exceeds-ceiling`） | C-19, C-23 |
| FR-015 | 封闭拒绝理由集与证据；不完整读数判失败 | C-18 |
| FR-016 | 不可分解路径（四形态映射既有六码；总优先级；`deciding_shape`；词表不扩展） | C-16 |
| FR-017 | 同一既有 reading record 的 `evidence.structure`；四可观察量；顶层 units 接缝；一次记录 | C-12, C-14, C-15, C-16, C-19, C-20 |
| FR-018 | 显式降级（`not_evaluated` + 声明理由；输入错误不判通过） | C-13, C-15 |
| FR-019 | 只读确定判定面（CLI 形态、退出码 0/1/2、finding 码、两面 schema、digest 重算） | C-08, C-09, C-10, C-11, C-12, C-15, C-17, C-18, C-20 |
| FR-020 | 引擎落点/标准库/零网络/零写入；全值经 `load_fact`；无域字面量（协议常量守卫钉住） | C-08, C-13 |
| FR-021 | 指针集成集成 owner；两树字节一致；零复述；flow-class 轴不动 | C-04, C-24 |
| FR-022 | 确认门控保持权威（零新增门/豁免/判据） | C-04 |
| FR-023 | 双身份分发（`--write` 生成、`--check` 零漂移、双形态同结果） | C-06, C-24 |
| FR-024 | 四 seeded 验收场景（+ 腿集 + seeded-red 翻转腿） | C-21, C-22 |
| FR-025 | 变更集封闭于声明目标集（含注册行、加性键扩展、镜像、载体） | C-03, C-07, C-21, C-24 |

## SC → Evidence 映射

| SC | 契约条款 | 计划验证路径 / 证据 |
|----|----------|---------------------|
| SC-001 | C-01, C-04 | `tests/contract/test_structure_review_owner.py`（owner 源/镜像、所有权、非 spec `shared/` 零复述扫描） |
| SC-002 | C-02, C-03, C-08, C-13, C-23 | `tests/contract/test_structure_review_declarations.py`（值域逐项钉死、注册行、加性键扩展、变异演练、越域输入错误） |
| SC-003 | C-14, C-16, C-20, C-22 | `scenarios/typo-fix`、`bot-request`、`reentry`、`degraded-facts` + `test_structure_review_scenarios.py`（单记录断言） |
| SC-004 | C-12, C-17, C-22 | `scenarios/multi-artifact` + `test_structure_review_judgement.py`（digest 重算、图良构） |
| SC-005 | C-18, C-19, C-23 | `scenarios/over-split`（`ceiling-two` / `reordered` 腿）+ 翻转腿 + 变异演练 |
| SC-006 | C-02, C-04, C-16, C-22 | `scenarios/{atomic-acceptance,single-writer,fixed-order,no-carrier}` + `serial-reason.yaml` 字节比较 |
| SC-007 | C-09, C-10, C-11, C-12, C-15, C-20 | `tests/contract/test_structure_review_judgement.py` + `test_structure_review_readonly.py`（逐字节确定、零写入、输入错误退出 2） |
| SC-008 | C-01, C-04, C-05, C-07 | `test_structure_review_owner.py`（集成 owner 两树字节一致、instructions 未变、MIEB 零引用、flow-class 不动、确认门控权威） |
| SC-009 | C-06, C-19, C-24 | `sync-mirrors.py --write/--check`、`cmp`、双形态同结果、`concurrency-check.py reading` 加块前后一致、五动作不变 |
| SC-010 | C-21, C-22, C-23, C-24 | 四场景 + 翻转腿经 `scripts/bash/run-tests.sh` 全绿；`validate-requirements.py` exit 0；`pre-analyze-check --stage plan` pass；`**Input**` 逐字；全量套件零新增失败名 |

## Mirror Mapping

| Source（框架源） | Mirror（运行时投影，`sync-mirrors.py --write` 生成） | Pair |
|------------------|-----------------------------------------------------|------|
| `shared/definitions/pre-action-structure-review-definitions.md` | `.specify/shared/definitions/pre-action-structure-review-definitions.md` | `shared → .specify/shared` |
| `shared/declarations/facts/pre-action-structure-review.yaml` | `.specify/shared/declarations/facts/pre-action-structure-review.yaml` | `shared → .specify/shared` |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml` | `shared → .specify/shared` |
| `scripts/python/structure-review-check.py` | `.specify/scripts/python/structure-review-check.py` | `scripts → .specify/scripts` |
| 无镜像面：五守卫模块、`tests/fixtures/structure-review/**`、`tests/contract/test_declaration_facts.py`、规格子树、`.specify/features/131-*.md`、`.specify/features.md` | — | 测试/规格/注册面不随框架分发 |

## Cross-Feature Boundaries

| Feature | 状态（2026-12-18 复扫） | 关系 |
|---------|------------------------|------|
| 093 Concurrency by Default | Blocked（其阻塞不转移） | 只按指针引用其 owner 与五事实（`subagent-definitions.md`、并发 fact、`concurrency-check.py`）；不编辑、不复述；本特性的 `evidence.structure` 附加块不改变其 `reading` 判定 |
| 095 Super Agent Role | Ready for Review | 执行协议与注入归 095 / `subagent-definitions.md`；本特性只按指针引用执行图协议 |
| 122 Super↔Sub Communication Channel | Implemented | 正交：不改通道选择/探测 |
| 070 Subagent Task Teams | Implemented | 边界：070 管阶段/团队边界工作包拆解；本线管请求级统一结构判定；引用其载体而不改写 |
| 094 Goal/Team Parallel | Ready for Review | 正交：目标/团队并行模型 |
| 064 Subagent Concurrency | Implemented | 正交：归属/生命周期/CLI 能力档案 |
| 060 Decompose Subagent Dispatch | Implemented | 正交：驱动分解机制；不新增派发 |
| 未来 MIEB 特性（若落地） | 本仓现状 0 命中 | 零依赖；只可按路径互引独立读数，绝不门控/消费/合并（FR-004） |

## Registry & Lifecycle

- 生命周期载体：`.specify/features/131-pre-action-structure-review.md`（`**Status**`: `Draft → Planned`；`## Planned Delivery` 两指针行 + plan 阶段事实）、`.specify/features.md`（仅 131 行 Status 与 Last Updated；`**Total Features**` 124 不变）。
- 登记规则 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules（本文件不复述）。
- `Draft → Planned` 判据 owner：`.specify/templates/feature-details-template.md` § Canonical Status State Machine（plan.md / data-model.md / contracts/ / quickstart.md 在位；Constitution Check 无未辩护 Fail 行）。
- 证据落点类：`.specify/specs/131-pre-action-structure-review/test-evidence/`、`checkpoints/`、`checklists/`（阶段证据，不属特性交付变更集，按阶段单列提交）。

## ai-harness 099 对照（只读设计输入，非运行时依赖）

| 099 概念 | 本仓落点 | 适配裁决 |
|----------|----------|----------|
| 定义 owner（306 行） | `shared/definitions/pre-action-structure-review-definitions.md` | 全部移植；路径与命名空间适配；无 `ah-` 前缀；去掉不存在的 `Partition declaration` / `Condition-(iv)` / MIEB 路径引用 |
| 声明 fact（105 行） | `shared/declarations/facts/pre-action-structure-review.yaml` | 值域按 clarify 固定（同形）；`not_evaluated` 指针读自 `effective-concurrency.yaml` |
| 判定引擎（921 行） | `scripts/python/structure-review-check.py` | 同接口（`--record/--repo/--json`、退出 0/1/2、JSON schema、常量集）；复用本仓 `script_interface_cli.py` / `declaration_reader.py` |
| 四契约 | `contracts/*.contract.md`（4 份 24 条款） | 语义移植；依据本仓 Clarifications（CL-01…CL-09）与既有守卫现状重写 |
| 四 seeded 场景 | `tests/fixtures/structure-review/scenarios/**` + 五守卫模块 | 落点按 clarify 固定；加 `over-split` 两腿；翻转腿形式固定 |
