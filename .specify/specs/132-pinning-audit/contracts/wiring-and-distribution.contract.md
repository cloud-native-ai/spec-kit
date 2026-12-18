# Contract: 事实登记、接线与分发（wiring-and-distribution）

**Feature**: 132-pinning-audit → Feature 132 Pinning Audit（钉住审计）
**FR 覆盖**: FR-010, FR-011, FR-012, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020
**载体**: `shared/declarations/facts/pinning-*.yaml`（4 份）、`shared/declarations/contract.yaml`、`templates/commands/plan.md`、`templates/commands/implement.md`、`shared/definitions/framework-map.md`、`scripts/python/sync-mirrors.py`（只消费）、`scripts/python/regen-command-copies.py`（只消费）、`tests/`（新增与同趟更新的守卫）。实体见 `data-model.md` E-3 / E-10 / E-11。

本契约规定四份声明事实的落位与登记、作者侧 / 消费侧命令接线、双身份镜像与分发、守卫编制与既有守卫同趟扩展、以及阶段证据闭合。它不规定声明语法与引擎行为（归 `declaration-and-emphasis.contract.md` 与 `audit-entry.contract.md`）。

## 条款

- **C-27** (four declaration facts and append-only registration): 四份事实 MUST 落 `shared/declarations/facts/`（`pinning-declaration-kinds.yaml`、`pinning-forms.yaml`、`pinning-finding-labels.yaml`、`pinning-scan-surface.yaml`），每份 MUST 带必填键 `fact` / `kind` / `statement` / `consumers`（含 `scripts/python/pin-audit.py`）/ `former_carriers`（空序列），`kind` ∈ {`closed-set`, `mapping`}，值域为 [[STR-005]] 2 值 / [[STR-006]] 2 值 / [[STR-007]] 10 标签 / [[STR-004]] mapping（`rule` = [[STR-003]]、3 族、`instruction_surface` = `.specify/instructions.md`、≥3 条 `exclusions`、恰 5 条 `non_observable`）。四份事实 MUST 经 `scripts/python/declaration_reader.py` 可读并在 `shared/declarations/contract.yaml` 的 append-only 事实登记块以 flat-key 追加登记（沿用 093 / 105 / 110 先例；不改既有键、不改 `registered_facts` 序列）；事实是唯一机器值域 owner，MUST NOT 在代码或散文里另立一份同值域副本——引擎的可发出条件表只在启动时与事实成员集做相等断言、失配即退出 2（FR-011 的「引擎条件集失配」条款），不构成第二值域 owner；守卫从事实读取期望集合复算。(FR-011, FR-012)

- **C-28** (author-side plan wiring): `templates/commands/plan.md` MUST 在既有 `## Skill Delegation` 节内、`- **Outputs**:` 条目之后新增恰一条 `- **Pinning (author side)**:` 指针条目（非阻断）：当 plan 强制一个契约内联块或指定一个被钉住的标题时，按 120 owner 文档记录的声明形态写下 pin 声明，并把这 plan 作为该块的 pinning artifact；指针 MUST 指向 `shared/definitions/pinning-definitions.md` 与 `shared/guidelines/pinning-guidelines.md`，MUST NOT 复制 owner 判据、不改命令既有步骤、不新增 `##` 节。(FR-015)

- **C-29** (consumer-side implement wiring): `templates/commands/implement.md` MUST 在既有 `## Skill Delegation` 节内、`- **Outputs**:` 条目之后新增恰一条 `- **Pinning (consumer side)**:` 指针条目（非阻断）：收尾时当树携带 pin 声明，运行 `python3 .specify/scripts/python/pin-audit.py --workspace-root <repo>` 一次，把 findings 与 exceptions 作为已披露的非阻断事实带入收尾报告；退出 3 的不可读载体 MUST 如实报告为不可读、绝不读为 clean；MUST NOT 自动修复、MUST NOT 把 findings 当作阻断门、不新增 `##` 节。(FR-016)

- **C-30** (dual-identity distribution and framework map): 全部框架源改动 MUST 先落 `shared/` / `scripts/` / `templates/`：`.specify/` 镜像 MUST 由 `python3 scripts/python/sync-mirrors.py --write` 生成（MUST NOT 手改）并 `--check` 无新增漂移（`scripts → .specify/scripts` strict 对、`shared → .specify/shared` 对）；命令模板变更 MUST 经 `python3 scripts/python/regen-command-copies.py` 再生全部 per-tool 副本（`.claude/commands/`、`.github/prompts/`、`.qoder/commands/`、`.opencode/command/` 各 2 文件）且 `--check` 零漂移；`shared/definitions/framework-map.md` MUST 以指针行登记新引擎 `scripts/python/pin-audit.py` 与四份事实（路径可解析），并在既有 owner-page 行的同一行内补注审计语义面（不改既有 `.specify/shared/...` 行计数断言）；fresh `specify init` 项目 MUST 经既有资产复制收到引擎、四份事实、更新后的 owner 文档与命令副本。(FR-017)

- **C-31** (deterministic guard roster with red/green fixtures): 新增守卫 MUST 覆盖全部新增行为且每项检查带红 fixture 与绿 fixture（含反例样本）：(a) 引擎——声明语法 / locator / 强调组 / 第二 owner / 双内联冲突 / 预算委派与 exception / 四态退出码与优先级 / 双跑一致 / 只读零写盘与无网络 / help / version / 未声明选项 / 事实缺失与损坏退出 2 / 源遮蔽与 instruction 面选边；(b) 四份事实——登记、必填键、成员与引擎一致性、事实成员变坏的退出 2 反例；(c) owner 页——新语义面可定位、两轴区分、既有闭集与计量不回退、109 字节差零；(d) 接线与分发——两模板接线行锚点、per-tool 副本零漂移、镜像无新增漂移、framework-map 行可解析、fresh-init 产物清单。全部守卫 MUST 经唯一入口 `scripts/bash/run-tests.sh` 运行、离线确定性；失败名相对 implement 起点冻结基线 `comm -13` 为空；新增脚本在 `scripts/python/script-interface-check.py` 下零新增违规。守卫编制为 5 个新模块：`tests/contract/test_pin_audit_engine.py`、`tests/contract/test_pin_audit_declarations.py`、`tests/contract/test_pin_audit_owner.py`、`tests/contract/test_pin_audit_wiring.py`、`tests/integration/test_pinning_audit_init.py`。(FR-010, FR-019)

- **C-32** (same-trip existing guard extension, never weakened): 既有 pinning 守卫与相关套件 MUST NOT 被削弱；仅当新结构扩展其钉值时在同一变更中扩展断言并披露——`tests/contract/test_pinning_owner_page.py`（`FACES` 元组加第 12 面名、`len(FACES)` 11→12，既有 11 面与三张闭集 / 计量断言保持）、`tests/contract/test_declaration_facts.py`（允许键集合并入 `POST_132_FACT_KEYS`，不放宽既有断言）；既有基线红项（`test_pinning_distribution.py` 的 `test_framework_map_rows` 与 `test_container_audit_empty_delta`）不因本特性新增测试失败名；既有测试断言不得削弱；新增 / 修改正文遵守双语与面向读者写作纪律。(FR-018, FR-019)

- **C-33** (stage evidence closure and fixed identity): requirements 阶段的规格、checklist、注册 / 详情与六项证据 MUST 保持有效；plan 阶段 MUST 产出设计产物 bundle（`plan.md` / `research.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md`）与阶段证据（`test-evidence/plan-gates.txt`、`plan-audit.md`、`plan.jsonl` 的 E3 `stage-status` 行：`status=not-run-docs-only`、`stage_base=2bdffee6a`、changed_paths 仅文档面）；本阶段不运行测试套件（唯一入口 `scripts/bash/run-tests.sh`，未调用裸 pytest）；固定身份 132 / slug `pinning-audit` / branch `132-pinning-audit` MUST 保持不变，不运行 `scripts/bash/create-new-requirements.sh`；既有 spec 目录（129 及更早）MUST NOT 被改写。(FR-020)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-27 | FR-011, FR-012 | `declaration_reader` 读取断言、登记检索、事实结构反例 |
| C-28 / C-29 | FR-015, FR-016 | 模板接线行定位（`## Skill Delegation` + `Outputs` 之后）+ per-tool 副本 `--check` |
| C-30 | FR-017 | `sync-mirrors.py --check` / `regen-command-copies.py --check` 零新增漂移；framework-map 行解析；fresh-init 清单 |
| C-31 / C-32 | FR-010, FR-018, FR-019 | 守卫红绿 fixture 经 `run-tests.sh` 运行；失败名 `comm -13` 为空；既有守卫不削弱 |
| C-33 | FR-020 | 阶段证据文件存在性与字段解析；测试预算 `not-run-docs-only` |
