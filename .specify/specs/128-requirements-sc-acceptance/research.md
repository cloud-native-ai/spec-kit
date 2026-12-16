# Research — Requirements SC Acceptance（需求模板与 SC 验收门）

**Feature**: 128-requirements-sc-acceptance | **Date**: 2026-12-16 | **Spec**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`

Phase 0 调查在 worktree `128-requirements-sc-acceptance`（stage base `297151456`，feature base `3152eaa216f281b881e5df14ca68180fac3e142c`）上以有界只读探针执行；完整读数见 `test-evidence/plan-baseline.txt` 与 `test-evidence/plan-sweep-readings.txt`。无外部来源评估；所有事实为 2026-12-16 本树实测。

## 实测读数（M-1…M-12）

- **M-1 模板锚点**：`templates/requirements-template.md` 193 行、6 个 H2（Related Feature / User Scenarios & Testing / Requirements / Success Criteria / Shared Strings / Clarifications）；无 Assumptions / Open Questions / Architecture；与 `.specify/templates/requirements-template.md` 逐字节一致。`templates/plan-template.md` 336 行、11 个 H2，无 SC 覆盖节；镜像一致。
- **M-2 绝对表述锚点**：`templates/requirements-template.md` line 138；`skills/internal/create-requirements/SKILL.md` step 11（line 119）；`shared/guidelines/requirements-guidelines.md` lines 22 / 33 / 44 / 134–150；`docs/reference/commands/requirements.md` lines 39 / 70。全仓检索 `technology-agnostic|No implementation details` 于 `tests/` 零命中（显式零命中，见 sweep F8）。
- **M-3 校验器**：`scripts/python/validate-requirements.py` 555 行；`LABELS` 六项；`path-marker` 仅在声明 `**Flow Class**` 的 spec 上判定；docstring 标签枚举由 `tests/contract/test_requirements_checker.py` 的 `REQUIREMENTS_CHECKS` 钉住。
- **M-4 门禁与声明层**：`pre-analyze-check.py` 1627 行；`shared/declarations/facts/driver-gate-roster.yaml` 42 行，`checks` 7 项、`stages` 3 项；`shared/workflow/expression-gates.md` 190 行，`G-req-clarity` 行写「六项结构检查」并列出六个标签，`G-plan-fact` 行点名 `pre-analyze-check.py --stage plan`。
- **M-5 声明类语料**：本树 `.specify/specs/*/requirements.md` 声明 `**Flow Class**` 共 49 份（含本规格）；49/49 携带以 `Assumptions` 开头的 H2 或 H3 标题且注释剥离后正文非空；缺失 0 / 空 0。既有要素（不含 128）：48 份，与 requirements 阶段读数一致。
- **M-6 受钉测试（plan 相关）**：`test_expected_artifact_set_contract.py` `PLAN_H2_SEQUENCE` 11 项（line 31，断言 line 93）；`test_decision_tension_contract.py` 钉 Constitution Check → Decision Tensions → Project Structure 相邻；`test_plan_fact_impact_contract.py` 的相邻性断言钉 Decision Tensions → Project Structure → Fact Impact Sweep 相邻；`test_acceptance_schema_ownership.py` 钉 plan 模板不含 distinctive domain literal（`in-scope` / `verified` / `resolved` 等）且不新增 `| Column | Content |` 表。
- **M-7 校验器相关受钉测试**：`test_requirements_checker.py` `REQUIREMENTS_CHECKS` 六项（line 47）、`REQUIREMENTS_CHECKS_053` 豁免 `path-marker`（line 59）、内联 `DECLARED_HEADER` 声明类 fixture（line 422）与 clean 声明 fixture（line 536）；`test_checker_form.py` 以 sibling pin 读标签集合（line 54）并在 line 313 以 `VR_CHECKS - {"path-marker"}` 枚举 053 豁免；`test_checker_form.py` 的标签分母断言要求新标签同趟豁免（053 既有产物不重写）。
- **M-8 门禁相关受钉测试**：`test_expression_gates_doc.py` 的检查项数断言以 `LABELS` 动态核对 owner 行的中文计数与全部标签名（`CHINESE_DIGITS` 含 `七`）；`test_acceptance_premises.py` 以 `--stage plan` 在 `tests/fixtures/acceptance-hardening/` 的 6 个 fixture（positive / inherited-clean / inherited-mutation / premise-mutation / runtime-gap-mutation / runtime-zero-row）上判定，且 `test_a_*` 断言 error 级 check 名 ⊆ 其四个固定名；`test_expression_gate_wiring.py` 内联 `_wired_fixture` 生成 `SC-001` 的 requirements/plan 并经 doc-consistency `count` 面委派 plan 门禁。
- **M-9 fixture 缺口（新门禁行为影响）**：`tests/fixtures/expression_line/requirements.md` 声明 `**Flow Class**: expression` 但缺 `## Assumptions`（被 `test_expression_line_pilot.py` S2 以 `validate-requirements.py` 判定）；6 个 plan 阶段 fixture 的 requirements 定义 SC-001 / SC-002 且无 Acceptance Scenarios SC 引用、其 plan 无覆盖节；`test_expression_gate_wiring.py` 内联 fixtures 的 `SC-001` 无覆盖链接。
- **M-10 基线门读数**：`sync-mirrors.py --check` 全部 pair `ok`（零漂移）；`scan-confirmation-gates.py --summary` = 30 blocking gates / 0 violations；`flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance` → `flow_class=execution / flow_type=- / source=declaration`；`validate-requirements.py` 本规格 `status ok`（366 行 / 32 definition rows / 3 shared strings，0 error / 0 warning）；`pre-analyze-check --stage requirements` decision=pass 0 error / 0 advisory。
- **M-11 相邻点锚点复核**：`create-plan/SKILL.md` § Phase 1（line 239 起，Output line 257）；`analyze-artifacts/SKILL.md` line 43；`clarify-taxonomy.md` line 95；`manage-constitution/SKILL.md` § Step 4（line 316 起）；四处与 requirements 阶段读数一致，本次零改动。
- **M-12 分发路径**：`src/specify_cli/__init__.py` 的 `copy_local_templates` 以 `templates/` 逐目录复制，两份模板的更新自动到达 fresh `specify init` fixture；`sync-mirrors.py` `MIRROR_PAIRS` 覆盖 `templates` / `skills/external` / `skills/internal` / `shared` / `scripts` / `agents`，`docs/` 无镜像。

## 决策（D-1…D-8）

- **D-1 owner 章节命名**：`shared/guidelines/requirements-guidelines.md` 新增 `## Section Contract (三节契约)` 与 `## Technology-Agnostic Exception (类作用域例外)`；`shared/workflow/acceptance-hardening.md` 新增 `## Success Criteria Acceptance Coverage`；三处为三节规则 / 例外 / 覆盖语义的唯一正文 owner（FR-017）。
- **D-2 校验器检测规则**：`assumptions-required` 扫描 H2/H3 标题文本以 `Assumptions` 开头者；剥离 HTML 注释与围栏代码块后无内容行判红；显式 `None` 或任一非空内容行判绿；仅 `_flow_class` 声明存在时判定（legacy 豁免）。新增标签追加在 `LABELS` 末位（7 项），docstring 枚举同趟更新。
- **D-3 plan 模板新 H2 位置**：`## Success Criteria Acceptance Coverage` 追加为末位 H2（`## Phase 1: Design Artifacts Summary` 之后），避免任何既有相邻性 pin 被破坏；`PLAN_H2_SEQUENCE` 同趟重钉为 12 项。
- **D-4 门禁覆盖算法**：requirements SC 定义集合为分母；来源 (a) 只认 `**Acceptance Scenarios**` 块内的编号条目行；来源 (b) 读 `## Success Criteria Acceptance Coverage` 节首个表格的三列（SC / scenario / verification path-evidence，位置列）；行有效 = 已定义 SC + scenario 有效（非空并指向有效验收场景：匹配 `US(\d+)\s*场景\s*\d+` 且 `US<n>` 解析到 requirements.md 既有 `### User Story <n>` 标题，或按序含整词 `Given`/`When`/`Then` 的 plan 级场景）+ evidence 非空；同一 SC 任一行无效即失败；无 SC 定义直接通过。检查只读文本、无 `flow_class` 分支、无网络/模型调用。
- **D-5 门禁接线**：检查实现落在既有 `pre-analyze-check.py` 并于 `--stage plan` 判定；检查名 `sc-acceptance-coverage` 进 roster `checks`（blocking、不入 `strict_exempt`、`stages` 不变）；`expression-gates.md` 仅 `G-plan-fact` 行加指针，不复制检查名、不新增算子行。
- **D-6 既有 fixture 兼容**：6 个 plan 阶段 fixture 的 `plan.md` 加 `## Success Criteria Acceptance Coverage` 表（覆盖 SC-001 / SC-002）；`test_expression_gate_wiring.py` 内联 wired fixture 加覆盖链接；`tests/fixtures/expression_line/requirements.md` 加 `## Assumptions` 非空节。既有断言不弱化，旧已关闭 spec 不改写。
- **D-7 契约测试模块划分**：4 个新契约模块（`test_requirements_sections_contract.py`、`test_tech_agnostic_exception_contract.py`、`test_sc_acceptance_gate_contract.py`、`test_requirements_sc_scope_contract.py`）+ `tests/fixtures/requirements-sc-acceptance/` fixture 树；通过 `scripts/bash/run-tests.sh` 运行，红先于实现。
- **D-8 写作与指针形式**：skills 内引用用带 `.specify/` 前缀的 shared 路径形式，docs/ 与模板沿用各自既有形式（邻例：shared 路径带或不带 .specify 前缀）；不改动 `requirements-guidelines.md` 中唯一一行 `shared/guidelines/user-facing-comprehension.md` 指针；新增文本避开 `scan-confirmation-gates.py` 的 blocking pattern 与 `test_user_facing_comprehension_pointers.py` 的 restated needles；requirements 模板新增注释不含 `判据` / `如何判定` 字样。

## 开放风险（R-1…R-3）

- **R-1** `check_counts` 会把 `N SC` / `N FR` 字面量当计数声明校验：plan 与 contracts 中只写 `22 FR / 10 SC` 这类与 requirements 一致的数字。
- **R-2** 新增契约模块若在 implement 期被放入 `tests/contract/`，`clause-form`/`pre-analyze` 会扫描其文本；新 contract 文件必须保持 `md-bold-closed` 形式（`**C-NNN**` 定义行）并经 `clause_extract.py` 验证。
- **R-3** 既有 plan 阶段 fixture 的 plan.md 被多个 closure/premise 腿读取；新增覆盖节必须避开 `§ Execution Premises` / `§ Inherited Blockers` 两个 skeleton 块（`pre-analyze-check.py` 按 section 边界读取），放在文件末尾即可。
