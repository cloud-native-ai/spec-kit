# Repair 1 Resolutions — 121-stateful-skills（analyze 修复回环 1）· 2026-12-04

**Input**: `.specify/specs/121-stateful-skills/test-evidence/analyze-report.md`（Round 1：0C / 5H / 11M / 8L；F-01 rejected）
**Brief**: `.specify/.tmp/sdd-loop/tmp/121-stateful-skills/brief-repair1.md`
**Plan constraint**: active（plan_commit = `318f92bb3`）；本阶段全部 plan-owned 触碰均为**缺陷纠正**（minor）。

## 1. Closed — HIGH（5/5）

| ID | Finding | Fix | Files |
|----|---------|-----|-------|
| E-01 | T023 编辑 `templates/skills-template.md` 后无 templates 镜像同步（最后一次在 T019） | T024 的 mirror 写命令并入 `--only templates`（T024 已 blockedBy T023，无需改依赖） | `tasks.md` T024 |
| F-02 | SC-003 声称两载体均含触发谓词与禁令，而 project 模式载体是纯指针编译行 | SC-003 按载体分别断言：standalone 块 = 反向门 + 字面量 + 触发谓词 + 禁令；project 载体 = 注册表两行 + 纯指针编译行（不承载字面量/谓词/禁令）；显式声明两载体不同构、互不推断 | `requirements.md` SC-003 |
| F-03 | T024 `--only skills` 匹配不到镜像对（实名 `skills/external\|internal`） | T024 selector 改为 `--only shared --only skills/external --only skills/internal --only templates` | `tasks.md` T024 |
| F-05 | SC-005 未点名冻结基线工件、比较单元、扫描器集，且无冻结任务 | SC-005 点名基线工件 `test-evidence/scanner-baseline.txt`、比较单元（逐 finding 输出行）、封闭三扫描器集（`scan-confirmation-gates.py` / `surface-interface-check.py` / `script-interface-check.py`）与零新增判据；T002（setup 区）增加基线冻结；T031 增加复跑比较 | `requirements.md` SC-005 / SC-005 Source；`tasks.md` T002、T031 |
| G-01 | checklist 阶段未记入 Feature 013（索引 Last Updated 与详情） | 索引 013 行追加 checklist 事实；详情 `## Latest Review` 与 `## Status Tracking` 各追加日期化记录；状态保持 `Implemented` | `.specify/features.md`、`.specify/features/013-skills-command.md` |

## 2. Closed — MEDIUM（10/11）

| ID | Finding | Fix | Files |
|----|---------|-----|-------|
| A-03 | FR-012 成员集在 Overview / Out of Scope 复述 | 两处改为纯指针（“不新增 FR-012 封闭成员集中的任何成员”） | `requirements.md` |
| C-01 | create-skills 义务漏写 standalone 提示块 | FR-009(1) 明确 “standalone 自包含提示块”；C-026 增 Step 3（正文规格）义务；T015 增 Step 3 编辑面 | `requirements.md`、`contracts/attribute-declaration.contract.md`、`tasks.md` |
| E-02 | fresh-init 夹具缺「清单」腿 | C-084 / T009 / T030 增 `skill-creation-quality-checklist.md` 状态性检查项指针腿 | `contracts/distribution-guards.contract.md`、`tasks.md` |
| E-03 | 覆盖图反向闭包不实：T027 未映射、T010 双登记 | FR-011 行补 T027；process-support 清单移除 T010（保留其 FR-010 登记），计数 5 → 4 | `tasks.md` |
| F-04 | 状态种类命名漂移 | US1 与 Key Entities 统一为 `feedback 条目 / 学习到的知识 / 记住的记忆` | `requirements.md` |
| F-06 | T020「61」与双树扫描单元不符 | 改为双树各 61（框架源 61 + 安装镜像 61），合计 122 个 `SKILL.md` | `tasks.md` T020 |
| F-07 | 4/5 契约头 `Spec:` 少列 FR | owner-page +FR-007；attribute +FR-004/FR-010；notice +FR-009/FR-012；distribution +FR-013（consumer 已完备） | 4 份 `contracts/*.contract.md` 头部 |
| F-08 | C-066 取证任务归 T032 实为 T035 | 条款表改为「T035 冒烟取证」 | `tasks.md` 条款覆盖表 |
| F-09 | 词汇表复述「默认无状态」 | 移除默认值复述，「默认读法」并入指针清单（真源为准） | `.specify/glossary.md` |
| F-15 | 技能包构成闭集与实仓子目录不符 | 包边界改为「技能目录整体」；顶层内容种类为事实读数、声明不作封闭成员集；同步 C-006 与 E-7 | `requirements.md` FR-004、`contracts/owner-page.contract.md` C-006、`data-model.md` E-7 |

## 3. Kept — 未修条目与 disposition

| ID | 严重度 | Disposition |
|----|--------|-------------|
| F-16 | MEDIUM | 保持原样：未列入本阶段单读法机械修复集（SC-002 正向腿的承载判读涉及「扫描单元 vs 夹具」两种读法）；由 analyze round 2 裁定 |
| A-01, A-02 | LOW | 保持原样：简报未列入机械可修集；交 analyze round 2 判定 |
| F-10…F-14 | LOW | 保持原样：同上 |
| F-17 | LOW | 保持原样：同上 |
| F-01 | HIGH（rejected） | 已驳回，无动作（附录证据边界保留在 Round 1 报告） |

## 4. PLAN-EDIT declarations（全部 minor）

- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/owner-page.contract.md` — F-07 header 补 FR-007；F-15 C-006 包边界对齐（F-15 为 C-006 的同一缺陷面）；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/attribute-declaration.contract.md` — F-07 header 补 FR-004/FR-010；C-01 C-026 增 Step 3 standalone 块义务；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/notice-carrier.contract.md` — F-07 header 补 FR-009/FR-012；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/contracts/distribution-guards.contract.md` — F-07 header 补 FR-013；E-02 C-084 增质量清单腿；分类=minor
- PLAN-EDIT: `.specify/specs/121-stateful-skills/data-model.md` — F-15 E-7 包边界字段对齐 FR-004/C-006；分类=minor

未触碰：`plan.md`、`research.md`、`quickstart.md`、`feature-ref.md`。

## 5. 自裁决假设（Assumptions，按简报「访谈式自行裁决并记录」）

- **F-05 扫描器集**：以 Round 1 报告点名的三个既有只读扫描器为封闭集（均已实读 `-h` 确认存在与调用形态）；基线冻结并入 T002（setup 区既有基线捕获任务的职责面），不新增任务以保持 35 任务计数与既有门禁读数稳定。
- **F-15 包边界**：选择「技能目录整体」为判据（可判定且与实仓一致），而不是把观测到的子目录枚举升级为新的封闭成员集（后者会随仓库演化再次漂移）。
- **E-03 T010 归属**：保留 T010 的 FR-010 登记（与其行内 `(FR-010; DoD-6, GATE-5)` 标签一致），从 process-support 清单移除。
- **E-01 顺序**：按简报允许的「并入 T024」实现（T024 已依赖 T023），不改 blockedBy。
- **C-01 Step 3**：create-skills 正文规格（Step 3）是写入 `## State Declaration` 与 standalone 块的所属步骤，义务落此与 C-026 的 Step 2/6/8 义务并列。

## 6. Deterministic gates（repair1-* 证据）

- `validate-requirements.py` → `status: ok`，0 error / 0 warning（242 行，20 definition rows，3 shared strings）— `repair1-validator.txt`
- `validate-tasks.py` → `PASS`，0 error / 0 warning — `repair1-tasks-validator.txt`
- `pre-analyze-check.py --stage requirements` 与 `--stage tasks` → `decision=pass`，errors=0，advisories=72（全部为计划内待建路径）— `repair1-pre-analyze-requirements.txt` / `repair1-pre-analyze-tasks.txt`
- `account-clause-coverage.py` → `status: ok`（FR 13/13；baseline 785 names 覆盖差值 0；`UNCOVERED-FR` 0；`clause-unparsable` 111 为语料基线伴生 warning）— `repair1-coverage.txt`
- `validate-decision-tensions.py --spec …` → `status: ok`（1 record，channel HIGH-or-0 = 0）— `repair1-tensions.txt`
- `glossary-utils.py --action validate` → `valid: true` — `repair1-glossary.txt`
- `sync-mirrors.py --check` → rc 0（六镜像对 byte-identical）— `repair1-mirrors.txt`
- 注册表守卫（唯一入口 `scripts/bash/run-tests.sh`，`SPECKIT_PYTHON=/usr/local/bin/python3`）→ 6 passed，rc 0 — `repair1-registry-guards.txt`
- `flow-class-check.py --action lookup --unit-id "spec:121-stateful-skills"` → `flow_class: execution` / `source: declaration` — `repair1-flow-class.txt`

## 7. Test budget（E3）

`targeted-set-v1`，stage_base=`42c2de2ac`：本阶段变更集全部为 spec 制品 / 注册表 / 词汇表 / 证据（无 `src/`、`scripts/`、`tests/`、`skills/`、`templates/`、`shared/` 可执行面变更）→ 文档型，定向测试集为空，E3 行以 `status=not-run-docs-only` 六项缩减字段记录（`repair1-stage-status.jsonl`）；注册表两个守卫作为行级辅助证据定向运行（6 passed，见 §6）。

## 8. 提交切片

- `a036acc4e` — 规格与 plan 制品修复（requirements / 4 contracts / data-model）
- `3b124386e` — tasks 修复
- `b93f9f3de` — 注册表与词汇表记录（features / 013 detail / glossary）
- 本提交 — 证据、E3 行与本决议记录 + wrap-up 引擎记录（run-determination / exec-quant / feedback）

## 9. ANOMALY

未发现异常（本阶段全部修复均为单读法缺陷纠正；无 plan-owned 实质变更）。