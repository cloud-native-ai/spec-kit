# Research: 127-deterministic-checklist-gate — Phase 0（现状实测与设计输入）

**Date**: 2026-12-16 · **Branch**: `127-deterministic-checklist-gate` · **Stage base**: `ab0cf3a9e`（checkpoint 02；feature base `3152eaa216f281b881e5df14ca68180fac3e142c`）
所有命令以仓库根（本 worktree）为相对基准、可复算；读数均为 2026-12-16 本仓实测，原始读数落
`test-evidence/research-measurements-2026-12-16.txt`（M-01…M-20）。本文件只提供设计输入，不是运行时规则正文
（规则叙述与示例的 owner 是 `shared/guidelines/checklist-methodology.md`，机器可读常量与接口的 owner 是
`scripts/python/validate-checklist.py`）。

## Q1 — 校验器引擎家族与脚本接口契约的现状是什么？

- **M-01 家族形态**：`scripts/python/validate-requirements.py`（555 行；`LABELS` 6 项；位置参数 + `--json`；
  退出码 0/1/2；`--json` 顶层键 `file`/`status`/`checks`(`{label,status,count}`)/`errors`(int)/`warnings`(int)/
  `scanned`；无 `findings` 数组）与 `scripts/python/validate-tasks.py`（704 行；同形）在位；
  `scripts/python/` 下 checklist 校验器/lint 缺席（`ls scripts/python | grep -i 'checklist\|lint'` 无命中）。
- **M-02 接口 helper**：`scripts/python/script_interface_cli.py`（642 行）提供 `configure_parser`、`VersionAction`、
  `guard_argv`、`version_text`；`validate-requirements.py` 采用 `_sig_guard(argv, declared=['--json'])` +
  `_sig_configure(parser)` 的既有形态（line 495–510）；`--version` 单行 `<script-name> <framework-version>`，
  版本运行时读 `pyproject.toml`（`requires-python = ">=3.8"`）。
- **M-03 新引擎落点**：[[STR-001]] `scripts/python/validate-checklist.py`（新文件）与镜像
  `.specify/scripts/python/validate-checklist.py`（`scripts` strict 镜像对，缺镜像即判失败）。
- **约束推论**：新引擎只读、标准库、零写盘、确定性；按 helper 契约回答 `-h/--help/--version`（在任何动作前、
  零写盘）并拒绝未知选项（退出 2）；退出码 0/1/2；`--json` 在家族同形之上加 `findings` 数组（FR-004）。

## Q2 — checklist 模板、方法指引、技能与命令模板的缺口现状是什么？

- **M-04 模板**：`templates/checklist-template.md` 44 行 / 1857 字节，与 `.specify/templates/checklist-template.md`
  `cmp` 逐字节一致（镜像基线 rc 0）；头部 meta 块（L3–L7）无 `**Readers**:` / `**Reading scenario**:`；
  `python3 scripts/python/doc-consistency-check.py --faces reader --path templates/checklist-template.md` →
  `faces: reader=fail`、`templates/checklist-template.md:1: reader-declaration-missing`、rc 1（实测，预期现状）。
- **M-05 方法指引**：`shared/guidelines/checklist-methodology.md` 178 行 / 9256 字节，与镜像逐字节一致；
  L80 `MINIMUM: ≥80% of items ...`、L81 markers `[Gap]/[Ambiguity]/[Conflict]/[Assumption]`、
  L95 `- Soft cap: If raw candidate items > 40, prioritize by risk/impact`；L99 起 `## Prohibited Patterns`；
  无校验器/lint 规则段与 `**Overflow**:` 声明语法；既有章节序列（Core Concept / Category Structure /
  How To Write Checklist Items / Content Consolidation Rules / Prohibited Patterns / Required Patterns /
  Example Checklist Types / Anti-Examples）需以加法方式保留。
- **M-06 技能与命令模板**：`skills/internal/create-checklist/SKILL.md` 162 行 / 10624 字节（镜像一致）：
  L3 description 含 `≥80% traceable ... soft-capped at 40`；L109 含 `**soft cap 40 items**`；
  L155 的编译后 Run Determination 行 source args 集合不含 `--feature`（banner L151 `AUTO-GENERATED`）；
  §5（L94–L115）承载 append-only recheck 形态（`recheck-<date>-<topic>.md` / `append-only` / `NEW file` /
  `requirement line` / `MUST NOT` / `refresh` / `in place` / `history`），被
  `tests/contract/test_review_p1_recheck_waiver.py` 逐字断言。
  `templates/commands/checklist.md` 73 行：L47 的 Outputs 含 `≥80% traceability, soft cap 40`；
  四个 per-tool 副本（`.claude/commands/speckit.checklist.md` 等）经 `regen-command-copies.py` 再生。
- **约束推论**：模板补两行非空读者声明（前 40 非空行内、围栏外、精确 `READER_MARKERS` 语法、无 spec 本地
  `[[STR-NNN]]` 占位）；方法指引收敛 soft cap（数值=常量指针；溢出声明 `[[STR-006]]`）并新增校验器/lint
  规则叙述与红/绿示例；create-checklist 与命令模板删去数值副本只留指针；§5 recheck 形态保留。

## Q3 — 三条机械 lint 的输入面与闭合词汇如何裁定？

- **M-07 requirements 定义行形态**：`requirements.md` FR/SC 定义行形如 `- **FR-001**: ...` /
  `- **SC-001**: ...`；SC 行以 `（承载：FR-xxx、SC-yyy）` 列表承载配对（本规格现状实测多处），FR 行可在正文
  点名 `SC-nnn`；`## Clarifications` 节为 append-only 历史，须从 lint 端点排除；纯叙述行不参与比对。
- **规则细则**（澄清已裁定，plan 以契约/数据模型固化）：见 `contracts/lint-rules.contract.md` C-17…C-23。
  闭合常量集中在引擎模块：`QUANTIFIERS`、`CONDITION_LEADERS`、`MODAL_VERBS`+档位、`CREDENTIAL_TERMS`、
  `CHANNEL_TERMS`、`TRACE_MARKERS`、`FORBIDDEN_LEADING`、`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`；
  `shared/guidelines/checklist-methodology.md` 按路径+常量名引用，不复述第二份词表/阈值（FR-014）。
- **设计补充（C-D4）**：`scope-predicate-drift` 的 `subject` 对问句项的「首个动词」需要确定性边界——引擎以
  封闭常量 `QUESTION_AUXILIARIES`（Are/Is/Do/Does/Did/Can/Could/Will/Would/Should/Shall/May/Must/Has/Have/Had）
  与 `PREDICATE_LEADERS`（methodology Required Patterns 的谓词词干的封闭集合，如 defined/specified/documented/
  quantified/clarified/addressed/included/excluded/required/consistent/measurable/covered/identified/
  validated/verified/tracked/mapped/referenced/resolved/tested/described/listed）实现「首助动词之后至首个动词前」
  的确定性截断；常量随引擎单一拥有并在方法指引按指针引用。

## Q4 — Wrap-up `--feature` 生成源修复与编译面传播面是什么？

- **M-08 生成源**：`scripts/python/run-determination.py`（1829 行）`ARG_MANIFEST["determine"]["source"]`
  （L103–113）不含 `--feature`/`--feature-id`；parser 在 L1664–1667 接受 `--feature` 与 `--feature-id`
  （`--feature` 为 requirement key、`--feature-id` 为 registry ID，不同号段）。`scripts/python/probe-utils.py`
  （1544 行）`_IDENTITY_FLAGS = ("--unit-id", "--unit-type")`（L945）；渲染器从 manifest 的 required+source
  渲染占位（L1037–1044），渲染器无需改动。
- **M-09 传播面实测**：`python3 scripts/python/probe-utils.py --action compile-embeds --check` →
  `87 units, zero drift`（rc 0）；87 个编译单元 = **27 个命令模板**（`templates/commands/*.md`，无 banner 的 6 个：
  `agents`/`constitution`/`decide`/`feature`/`humanize`/`migrate`）+ **60 个技能 SKILL.md**
  （18 external + 42 internal；唯一无 banner 的技能：`skills/internal/manage-anchor/SKILL.md`）。
  每工具命令副本 4 目录 × 33 = 132 文件；本轮编译面变更触及 27×4 = **108 个副本**；技能镜像 60 个
  （`.specify/skills/**/SKILL.md`）。全量编译面在 `ARG_MANIFEST` 增列 `--feature` 后同增
  `--feature <FEATURE>` 占位（机制级传播，FR-020 接受）。
- **M-10 字节上限余量实测**：`tests/contract/test_feedback_step_reference_form.py` `MAX_SECTION_BYTES = 2500`；
  当前最大编译段 = `skills/external/humanize-conclusion/SKILL.md` **2389 B**（余量 111 B）；加
  `--feature <FEATURE> `（20 B/单元）后预计 ≤2409 B，仍低于 2500 B；`tests/contract/test_docs_step_injection.py`
  命令面预算 `< 2500`，当前最大命令段 `templates/commands/requirements.md` **2008 B**，加 20 B 仍远低于预算；
  `tests/contract/test_stateful_skill_notice.py` 同一 2500 B 常量，同类余量（命中记为 coincidental）。
- **约束推论**：只改 `run-determination.py` 的 manifest source 列表（增 `--feature`），按固定顺序
  `probe-utils.py --action compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 整体传播；
  不手改编译段；`--feature-id` 保持 parser-only。

## Q5 — sanitize / migrate `unknown-residue` 修复入口现状？

- **M-11 现状**：`skills/internal/sanitize-materials/SKILL.md`（510 行 / 33753 字节；镜像一致）Layout lane 起于
  L399（L1–L4、`anchor-layout-migrate.py`）；全文无 `unknown-residue` 字样。`src/specify_cli/__init__.py`
  两处 `unknown-residue` 拒绝理由（L4543–4553 规划器 reason、L5111–5117 容器 refuse reason）写
  `repair entry: move or remove these objects manually after review, then re-run specify migrate`；
  `docs/reference/commands/migrate.md` L83 的 `unknown-residue` 行未点名修复入口。既有测试
  （`tests/integration/test_store_layout_migration_us1_us2.py:323`、`us3_us6.py:169,171,284`、
  `test_migrate_us2_safety.py:186`）断言 `"unknown-residue" in reason`，不依赖旧修复入口措辞。
- **约束推论**：`sanitize-materials` 的 layout/migration 指引逐字点名 `/speckit.sanitize --lane layout`
  （[[STR-002]]）为 `unknown-residue` 修复入口；`src` 两处拒绝理由与 `docs` 对应行同指该字面量（纯文本对齐，
  零删除/保留容器/exit 3 语义与既有断言不变）；字面量由 `tests/contract/test_checklist_gate.py` 守卫。

## Q6 — 镜像、分发与测试入口的基线能力？

- **M-12 镜像/编译/副本基线**（2026-12-16）：
  - `python3 scripts/python/probe-utils.py --action compile-embeds --check` → `87 units, zero drift`（rc 0）。
  - `python3 scripts/python/regen-command-copies.py --check` → `OK: all per-tool command copies match the source templates.`（rc 0）。
  - `python3 scripts/python/sync-mirrors.py --check` → rc 0：`templates/ == .specify/templates/ (23 files)`、
    `skills/external/ == .specify/skills/ (540 files)`、`skills/internal/ == .specify/skills/internal/ (163 files)`、
    `agents/ == .specify/agents/templates/ (20 files)`、`scripts/ == .specify/scripts/ (140 files)`、
    `shared/ == .specify/shared/ (140 files)` 全部 byte-identical；六条 projection ok。
  - `MIRROR_PAIRS`（`sync-mirrors.py` L93–100）六对：`templates`（排除 commands）、`skills/external`（排除
    site/internal）、`skills/internal`（排除 site）、`agents`、`scripts`（**strict**）、`shared`。
- **M-13 分发 fixture 实测**（受制裁临时根 `.specify/.tmp/127-plan-fixture-*`，一次操作内清理）：
  以 `specify_cli.copy_local_templates(project, "claude", "sh")`（资源根=仓库根）实测 fresh init：
  `.specify/templates/checklist-template.md`（1857 B）、`.specify/shared/guidelines/checklist-methodology.md`
  （9256 B）、`.specify/scripts/python/validate-requirements.py`（scripts 树复制入口，26321 B）、
  `.specify/skills/internal/create-checklist/SKILL.md`（10624 B）全部存在；`.specify/scripts/python/` 59 个
  `.py` 文件被整树复制。→ 新校验器与更新后的模板/方法指引将随既有 `copy_tree_with_rewrite` 抵达 fresh 项目。
- **M-14 测试入口**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only
  tests/contract/test_validate_tasks_green_semantics.py` → `9 tests collected`（rc 0）；
  `run-tests.sh --help` 列出 `--names-out <file>`（名称级失败清单）与 `--full`——EP-006 机制成立。
- **M-15 类别读取**：`python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id
  "spec:127-deterministic-checklist-gate"` → `flow_class: execution`、`flow_type: -`、`source: declaration`
  （rc 0）——与驱动派发四元组一致（execution；无表达类增补校验）。

## Q7 — 既有守卫钉值与 Fact Impact Sweep 读数？

- **M-16 既有钉值测试命中**（完整记录见 `plan.md` § Fact Impact Sweep）：
  - `tests/contract/test_expression_compatibility.py`：`skills/internal/create-checklist/SKILL.md` 在
    `_FEATURE_087_BANNER_ONLY`（L941）——本特性对技能正文的实质编辑必须将其移出该元组并登记
    `ALLOWED_POST_BASELINE_CHANGES` 内容条目（新 markers）；`templates/commands/checklist.md` 的 stage
    allowance（L898–902）markers 保留即继续成立；`skills/internal/sanitize-materials/SKILL.md` 的既有 allowance
    markers 保留即成立。另：该测试引用的 069a 哈希清单路径 `.specify/specs/069a-flow-classification-docs-gates/`
    已归档到 `.specify/archive/specs/`（既存基线缺陷，非本特性引入；本特性不修该归档路径）。
  - `tests/contract/test_feedback_step_reference_form.py`（`MAX_SECTION_BYTES = 2500`，L43；L39 注释 `~2135 B`
    已陈旧，实测当前最大 2389 B）、`tests/contract/test_docs_step_injection.py`（L163 注释 `~1777 B` 陈旧）：
    刷新实测尺寸注释即可，断言阈值不变、不削弱。
  - `tests/contract/test_compile_propagation_order.py`：无字面钉值变更；同趟补充 manifest/编译面
    `--feature <FEATURE>` 的传播断言（强化）。
  - `tests/contract/test_review_p1_recheck_waiver.py`：§5 pinned literals（L49–75）；§5 编辑保留全部字面量，
    同趟新增校验器调用断言。
  - `tests/integration/test_store_layout_migration_us1_us2.py` / `_us3_us6.py`：`unknown-residue` 断言保留；
    同趟可加修复入口字面量断言（FR-025 列名）。
  - 零命中事实（F1–F4：新引擎/规则名/闭合常量/soft-cap 数值副本/`Overflow` 在 `tests/**/*.py` 均零命中）；
    `tests/contract/test_stateful_skill_notice.py` 的 2500 B 常量命中（同预算余量，coincidental）。
- **M-17 代码面约束扫描**：`test_shipped_surface_client_neutrality.py` 禁 shipped 文件出现 `Feature \d{3}` /
  `req \d{3}` / `.specify/specs/\d{3}-`；`test_bilingual_expression.py` 对三个 STR 字面量做唯一消费点扫描；
  `test_expression_gate_wiring.py` A6 的 `ENGINE_TOKENS` 仅含 `flow-class-check.py`/`expression-gates.md`/
  `doc-consistency-check.py`——新引擎名不触发闭集；`test_command_family.py` 扫描 `scripts/**/*.py` 禁止单行
  出现 ≥2 个 `/speckit.*` 字面量（新引擎不得在内置规则里写多条 `/speckit.*` 固表）；`test_seal_template` 等对
  `sanitize-materials` 的既有 marker 断言需保留。

## Q8 — 继承阻断与依赖面抽取读数？

- **M-18 依赖声明集**（requirements § Related Feature 候选）：`003` / `010` / `114` / `115` / `119`。
  - 详情文件：`003`/`010`/`114`/`115`/`119` 五份均存在，均无 `## Deferred` 节。
  - `verification.md`：`114`（SC-001…007 全 pass）、`115`（SC-001…006 全 pass）、`119`（SC-001…008 全 pass，
    `deferred_tasks=` 为空）；`003`/`010` 无 spec 目录与 verification.md。
  - 三源抽取结果：**0 行**待处置定位符。表以 `—` 哨兵行记录零行读数，全部 `not-applicable`。
- **M-20 依赖声明块格式**（`pre-analyze-check.py` `declared_dependency_files`）：只读
  `**Dependency artifacts (declared, never implied)**` 块内反引号 `.md` 路径；缺失路径跳过不报错，但须声明真实
  存在的详情/verification 路径，且声明自身 artifact 被排除。

## 冲突消歧（C-D）

- **C-D1 — 069a 清单路径归档漂移**：`tests/contract/test_expression_compatibility.py` 仍指向
  `.specify/specs/069a-flow-classification-docs-gates/notes/...`，该目录已归档至 `.specify/archive/specs/`
  （git 历史实测：`c5b17a9fc` 归档）。属既存基线缺陷；本特性只登记 create-checklist 的 allowance 更新，
  不修归档路径（超出范围）。
- **C-D2 — manifest 变更的全量扇出**：`--feature` 加入 `ARG_MANIFEST["determine"]["source"]` 会重写 87 个编译
  单面 + 108 个 per-tool 副本 + 60 个技能镜像（EAS 逐文件枚举，总数 255 个扇出成员）。字节余量实测仍足
  （M-10）；`compile-embeds --check` 指纹由 registry 派生，registry 未改则指纹不变，`test_compile_propagation_order.py`
  仍绿。
- **C-D3 — `--lint` 模式语义**：不带 `--lint` 跑默认结构模式五项检查——四项结构检查加 soft-cap 检查
  （`checks[]` label `soft-cap`）；带 `--lint <rule|all>` 仅跑所选 lint 规则（`checks` 与 `findings` 以规则名
  承载 lint 结果），不隐式叠加结构检查——与 FR-010 对偶，避免同一 JSON 的 `checks` 混合两套标签集。
- **C-D4 — subject 提取的确定性边界**：见 Q3；`QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS` 为引擎模块级常量，
  随 `QUANTIFIERS`/`CONDITION_LEADERS` 一并单一定义。
- **C-D5 — soft-cap 声明位置与告警形态**：`**Overflow**:` 声明只在头部 meta 块（首个 `##` 标题之前的行）识别；
  > `SOFT_CAP_ITEMS` 且缺声明时发一条 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding；
  以 `checks[]` 条目 `label=soft-cap` 承载（无声明超限 `count=1`、`status=pass`；有效声明或 ≤ 上限 `count=0`、
  `status=pass`；`warnings` 计数 +1，不改变由 error 决定的退出码与总 `status=ok`）。
- **C-D6 — `--requirements` 默认推导与缺省失败**：checklist 位于 `checklists/` 时取其上两级目录
  （`<spec>/requirements.md`，即 checklist 的 `parent.parent`），否则取同目录 `requirements.md`；缺失/不可读/
  不可解析一律退出 2（不允许降级为「跳过追溯解析」的假绿）。

## 设计结论（供 plan 收敛）

1. 单一引擎 `scripts/python/validate-checklist.py`（[[STR-001]]）+ strict 镜像：CLI/接口/退出码/JSON schema
   见 `contracts/engine-interface.contract.md`；默认结构模式四项结构检查 + soft-cap 检查见 `contracts/check-rules.contract.md`；
   三条 lint 见 `contracts/lint-rules.contract.md`。
2. 模板/方法指引/技能/命令模板/驱动指针/分发见 `contracts/template-methodology-wiring.contract.md`；
   相邻修复/传播/守卫/范围闭合见 `contracts/adjacent-distribution-guard.contract.md`。
3. 引擎常量是闭合词汇/阈值的唯一定义点；方法指引是规则叙述、溢出语法与红/绿示例的 owner 页；模板、技能与
   命令模板只按指针引用（FR-014）。
4. 测试落点：`tests/unit/test_validate_checklist.py`（引擎红/绿 + 接口行为）、
   `tests/contract/test_checklist_validator.py`（接口/schema 契约）、`tests/contract/test_checklist_gate.py`
   （模板/方法指引/Wrap-up/sanitize/driver 指针/分发守卫）；受钉既有测试按 Fact Impact Sweep 同趟更新不削弱。
5. 同作者评分按 `.specify/shared/workflow/objective-analysis-gate.md` 委派两个不相交作用域的 fresh-context
   只读审计，结果落 `test-evidence/plan-audit.md`。
