# Research: 124-docs-pattern-discipline — Phase 0（现状实测与设计输入）

**Date**: 2026-12-11 · **Branch**: `124-docs-pattern-discipline` · **Stage base**: `7e24a540b`
所有命令以仓库根（本 worktree）为相对基准、可复算；读数均为 2026-12-11 本仓实测。

本文件回答 plan 前的八个问题（Q1–Q8），每条结论携带实测读数（M-NN）；冲突消歧记 C-DN。它只提供设计输入，不是运行时规则正文（R1/R2 正文的唯一落点仍是 `docs/concepts/documentation-model.md`，FR-017）。

## Q1 — 文档语料与 R2 声明的现状是什么？

- **M-01 语料规模**：`find docs -name '*.md' | wc -l` → **99**；六个正式类型目录 **91**（`concepts` 13 / `tutorials` 2 / `tasks` 1 / `reference` 68 / `decisions` 6 / `contribute` 1）；`docs/notes/` 7；`docs/archive/` 1。与 requirements § 现状锚点一致。
- **M-02 Readers 声明现状**：`grep -rl '\*\*Readers\*\*' docs --include='*.md' | wc -l` → **1**（`docs/decisions/0004-two-track-strategy.md`）；`**Reading scenario**` 同数。四份根保留入口（`README.md` / `ARCHITECTURE.md` / `CONTRIBUTING.md` / `CHANGELOG.md`）均无声明。
- **M-06 owner 页基线 finding**：`python3 scripts/python/doc-consistency-check.py --action verify --path docs/concepts/documentation-model.md --faces reader --format json` → `faces.reader=fail`，恰 1 条 `reader-declaration-missing`（缺失 `readers` / `reading_scenario` 两行）。即：本线要增补 R1/R2 的 owner 页自身尚无 Readers/Purpose 声明（FR-021 要求本线补两行）。

**结论**：既有语料对 FR-012 的声明规则大体未合规，基线必须冻结（FR-023），判据为零新增而非全绿。

## Q2 — 断链（broken-link）的既有机械面与现状读数？

- **M-05 validate 现状**：`python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .` → JSON `violations` 共 **4** 条，全部非链接类：`root-entry-oversize`（`CHANGELOG.md` 86 行 > 60、`README.md` 62 行 > 60）与 `note-frontmatter`（`docs/notes/` 两份）；**`broken-link` 计数 = 0**。
- **能力在位**：`docs-utils.py` 的 `check_links()`（`skills/external/create-docs/scripts/docs-utils.py:200`）以 `LINK_RE` 扫描相对链接、剥离 `#anchor` 与代码块/行内代码，目标缺失即产出 `kind="broken-link"`；`--action fix-links` 提供既有修复动作。requirements 的 EP-003 由本读数与 `--help` 复核成立。

**结论**：能力在、今日语料零断链；守卫的断链反例必须在夹具树上构造（C-D2），“零断链”是当前读数而非结构性保证。

## Q3 — 单一机器可读索引（R2 owner 裁决）的现状载体是什么？

- **M-03 区域索引**：`find docs -name 'index.md'` → **4** 处：`docs/decisions/index.md`、`docs/notes/index.md`、`docs/reference/history/index.md`、`docs/tasks/index.md`；`docs/concepts`、`docs/tutorials`、`docs/reference`（根）、`docs/contribute` **无** `index.md`；不存在 `docs/index.md`。
- **根入口**：`README.md`（62 行）以 `## 📚 Documentation Navigation` 表按区域指路（`docs/concepts/`、`docs/tasks/`、`docs/reference/`、`docs/decisions/`）；`CONTRIBUTING.md` 与 `ARCHITECTURE.md` 有文件级链接，`CHANGELOG.md` 无入站链接。
- **M-13 Documentation Map**：`.specify/instructions.md` § `## Documentation Map` 为一张 **24 行** 的「Document | Location | Purpose | Key Content」表（环境级关键文档指针表，含 `.specify/` 与 `docs/` 条目）。它是 `/speckit.instructions` 生成的工件面，不在本线允许差异集 ①–⑩ 内（C-D3）。
- **owner 事实对照**：create-docs Desired-State Baseline item 1 已声明 `README.md` = “Root entry; indexes all of `docs/`”（`skills/external/create-docs/SKILL.md:40`），与 FR-015 的裁决一致——裁决句本身落 `docs/concepts/documentation-model.md` 的 R2 节（唯一落位）。

**结论**：docs 根索引层（README 导航 + 区域 `index.md`）是既有的、可被 reconcile 写入的单一索引面；Documentation Map 保持其既有生成流程，本线不加行、不改文件，只落一条角色句（R2 节）。

## Q4 — 孤儿文档的现状读数如何度量？

- **M-04 孤儿基线**（内联只读脚本，2026-12-11）：正式文档集 = 六类目录递归 `*.md`（91）+ 四份根保留入口 = **95**。索引面 = `README.md` + 全部 `index.md`（4 份）。判定 = 目标文件被索引面的 markdown 链接**直达**（目录链接不算文件直达）。
  - 可达 **16**；孤儿 **79**（名称级清单留档于 `test-evidence/research-measurements.txt`）。
  - 79 的构成包括本线 owner 页 `docs/concepts/documentation-model.md` 与整片 `docs/reference/`（根目录无 `index.md`）、`docs/concepts/` 全目录等。
- **判定口径的边界**：notes 由 frontmatter/生命周期治理、经 `docs/notes/index.md` 检查（A-03），不进此基线；`archive/`、`assets/`、`public/`、`.speckit/` 非文档。

**结论**：孤儿基线巨大且真实；本线 MUST NOT 修复（允许差异集不含语料文件），MUST 具名冻结并在守卫中做名称级集合差（FR-023、SC-010）。

## Q5 — 既有守卫对将要编辑的四个交付面已钉了什么？

- **M-08 `templates/commands/docs.md` 的钉值**（`tests/contract/test_docs_command_template.py` + `tests/integration/test_docs_command_scenarios.py`）：
  - 测试条款 c3（`test_c3_section_order`）：`## ` 顶层章节序列 MUST 恰为 `["## User Input", "## Glossary", "## Outline", "## Wrap-up", "## Handoffs", "## Default Response"]`（`test_c3_section_order`）；集成侧再钉「base commit 章节序列 + `## Default Response`」（`test_c018_top_level_sequence_unchanged_and_confirm_literal_kept`）。→ 本线新增内容只能落在 `## Outline` 内的 `###` 子节。
  - 测试条款 c7（`test_c7_thin_dispatch_references`）：`R0 需求解析` MUST NOT 出现在命令模板（thin dispatch）；`stop-and-confirm` 字面必须保留在 `### 分派` 之前。
  - 测试条款 c8（`test_c8_feedback_step_conformance`）：Wrap-up 面为 AUTO-GENERATED，feedback unit-id 必须为 `"/speckit.docs"`。
  - 测试条款 c11b（`test_c11b_discovery_routes_index_refresh_and_forbids_alias_edits`）：命令文本必须保留 `human index`、`/speckit.instructions`、`.specify/instructions.md`、`Documentation Map` 与「must not edit compatibility instruction aliases」句——本线新增索引义务与该句同向，不冲突。
  - 测试条款 c10（`test_c10_runtime_copies_exist_for_every_present_tool`）：四份 per-tool 副本存在性由 `speckit.history` 副本推导。
- **M-09 `skills/external/{create-docs,improve-docs}/SKILL.md` 的钉值**（同两文件）：
  - create-docs § Desired-State Baseline MUST 恰有 **5 个编号条目**（`test_c007_baseline_single_owner` 的 `len(items) == 5`）；"diagram obligation" 短语 MUST NOT 出现在 baseline 之外；R6 必须保留 `converged` / `clean` / `convergence` / `exempt` / `legal|not a residual`；tier 表恰两个动作类 + 一个不存在类。
  - 两技能 `SKILL.md` 均 < 500 行（现 182 / 169）、`## Wrap-up` 编译面、`skill:<name>` unit-id 必须保留。
  - improve-docs：`improve-skills`、`one existing document`、`Never create, move, rename, or archive`、`hand off`、`never rewrite`、`docs/.speckit/target-structure.md`、`cross-run non-document contract` 字面必须保留。
- **M-12 owner 页的稳定性约束**（`tests/integration/test_docs_command_scenarios.py`）：`test_c021_path_unchanged` 对 base 提交 `24cb4edc` 只允许 `M` 状态（改名/删除判红）——本线修改该文件合法；`test_c020_reader_projection_bounded` 要求 `## Diagram Obligation for Readers` 节 ≤ 12 非空行并含 `arrive with` / `exempt` / `reported` 三点——既有节字节级不动即满足。
- **M-11 唯一测试入口**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_docs_command_template.py` → `22 tests collected`，rc 0。收集能力与路径选择经唯一入口生效（EP-005 机制面成立；名称级失败基线的实际冻结是 implement 派发前的驱动动作，同 123 PA5）。

**结论**：四个交付面的编辑形态被既有守卫精确约束——命令模板只加 `###` 子节；create-docs baseline 只加非编号段落、索引义务挂 Reconcile Loop 的 R2/R6；improve-docs 只加指针与验证义务；owner 页只做追加与顶部声明行。新增契约测试 MUST NOT 削弱上述任一断言。

## Q6 — 既有检查器能被新守卫复用哪些机械面？

- `scripts/python/doc-consistency-check.py`（`--help` 实测）：
  - `--action verify --faces reader` → `check_reader(paths, root)`：前 **40** 非空行窗口（`READER_WINDOW = 40`）、标记 `**Readers**:` / `**Reading scenario**:`、值非空；finding 代码 `reader-declaration-missing`（`scripts/python/doc-consistency-check.py:141`、`:360`）。
  - duplicate 面：`duplicate-fact` 代码；`--owner-path` 把比较侧收窄到指定 owner（FR-006 候选 (a)，保留为补充消费）；近拷贝阈值常量 `DUPLICATE_FUZZY_MIN = 40`。
  - `--action structure` 属表达类计划面（077），本线为执行类，不产出 `## Document Structure`（模板 CLASS CONDITION 明示执行类 MUST NOT 被要求产出）。
- `skills/external/create-docs/scripts/docs-utils.py`：`--action validate` 输出 JSON（stdout 即 JSON），`broken-link` 检出剥离锚点与代码内容；`tests/contract/test_docs_utils_cli.py` 演示了经 `tests/script_api.py::run_engine_in_process` 在进程内调用引擎的既有模式。
- 守卫模块可经同一入口复用：reader 面直接复用引擎（`--faces reader --format json`），断链面复用 `--action validate` 的报告（或 `broken_links()` 函数），不复制引擎判据（避免第二判据面）。

**结论**：五面守卫中 (i)(iii) 复用既有引擎；(ii)(iv)(v) 为测试本地解析，其中 (iv) 的近拷贝判定复用 `DUPLICATE_FUZZY_MIN = 40` 的既有常量语义——零新增判据面。

## Q7 — 两顶帽子的镜像与副本现状基线？

- **M-10 副本再生成**：`python3 scripts/python/regen-command-copies.py --check` → `OK: all per-tool command copies match the source templates.`，rc 0。docs 命令副本四份在位（`.claude/commands/speckit.docs.md`、`.github/prompts/speckit.docs.prompt.md`、`.qoder/commands/speckit.docs.md`、`.opencode/command/speckit.docs.md`）。
- **M-10 技能镜像**：`python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` → `ok skills/external/ == .specify/skills/ (8 files, byte-identical)`，rc 0。两技能的镜像目录均在位。
- `.specify/templates/commands/` 已 RETIRED（模板与测试双证：`sync-mirrors.py` 注释 + `test_c1_source_and_mirror`）；命令面只经 `regen-command-copies.py` 扇出。

**结论**：EP-004 成立。镜像义务判据 = 相对上述基线零**新增**漂移；编辑只发生在框架源（`templates/commands/docs.md`、`skills/external/*`）。

## Q8 — 继承阻断与依赖面的抽取读数？

- **M-14 依赖在位**：`037`（详情文件在位、无 spec 目录）、`087` / `051` / `113` / `120` / `079`（详情 + `verification.md` 均在位）。
- 按 `shared/workflow/acceptance-hardening.md` § Inherited Blockers 的三源抽取（详情 `## Deferred` / verification 的 `blocked|deferred|partial` 状态行 / 非空 `deferred_tasks=`）：
  - `087`：`SC-007_status=partial`、`SC-010_status=partial`（2 行）；`deferred_tasks=` 为空（0 行）；详情无 `## Deferred`。
  - `051`：`SC-001_status=deferred`、`SC-002_status=partial`、`SC-005_status=partial`、`SC-006_status=deferred`、`SC-007_status=partial`、`SC-018_status=partial`（6 行）+ `deferred_tasks=T034,T060,T061`（1 行）。
  - `113` / `120` / `079`：状态行 0、`deferred_tasks=` 为空或无行、详情无 `## Deferred`；`037` 无 verification、详情无 `## Deferred`。
  - 合计 **9 行**待处置，全部 `not-applicable`（各自特性的验收/延期读数，不构成本特性的前置测量）；零行读数以一条 `—` 哨兵行处置。
- 本特性与六依赖的关系均已在 requirements § 边界声明（037 引擎身份、087 图载体、051/079/113/120 正交）。

## 冲突消歧（C-D）

- **C-D1 — 声明基线的分母**：requirements 记 `Readers 1/91`（正式六类），本阶段主体集含根保留入口后为 `1/95`。两者不矛盾：分母按 `A-03` 的正式文档集定义分别为「六类递归」与「六类递归 + 根保留入口」；冻结基线同时记录两个分母，比较一律用名称级集合差。
- **C-D2 — 断链能力 vs 断链现状**：requirements 记 “validate 已产出 broken-link”，今日 validate 读数为零断链。结论：能力与 finding 种类在位，语料当前无断链；守卫的断链反例在夹具树构造，R2 的“断链在 reconcile 中检出”以夹具红 + 既有引擎承载。
- **C-D3 — Documentation Map 的语言边界**：FR-015 的“去重路径”发生在未来 Map 刷新时归 `/speckit.instructions`；本线允许差异集不含 `.specify/instructions.md`，故本线对 Map **零编辑**，角色句只落 R2 节。命令模板中既有的 Documentation Map 句（c11b 测试钉值）保持原样。
- **C-D4 — create-docs baseline 恰五个编号条目**：索引义务 MUST NOT 作为第 6 个编号条目进入 Desired-State Baseline（`test_c007_baseline_single_owner` 判 `len(items)==5`）；落点改为 baseline 内一条**非编号**段落 + Reconcile Loop 的 R2（desired state 维度扩展）与 R6（验证义务）的增量。
- **C-D5 — 命令模板的章节契约**：新增义务只能以 `###` 子节落在 `## Outline` 内；不得新增 `## ` 章节、不得写 `R0 需求解析` 字样（c7 测试反钉）。
- **C-D6 — “two dimensions”措辞**：create-docs R2 现文为 “two dimensions（structural + diagram）”。扩展为三类维度（+ index/declaration）不触发任何既有断言（无测试钉该字面，M-09 已核）。

## 设计结论（供 plan 收敛）

1. 规范正文唯一落位 `docs/concepts/documentation-model.md`：追加两个 `##` 节（R1 / R2）+ 顶部 Readers/Purpose 两行；既有节字节级不动（M-07 / M-12）。
2. 接线为指针：`templates/commands/docs.md`（Outline 内 `###` 子节）、`skills/external/create-docs/SKILL.md`（baseline 非编号段落 + R2/R6 义务增量）、`skills/external/improve-docs/SKILL.md`（evidence/verify 指针与声明检查义务）。
3. 机械守卫 = 单一新模块 `tests/contract/test_docs_pattern_discipline.py`（五面：链接解析+断链反例 / 孤儿+基线相对零新增 / Readers+Purpose 声明 / R1 指针面+Source 路径解析 / owner 文本结构地标）；锚点完整性与 R1 语义判断留评审（A-07 裁定）。
4. 基线诚实：编辑前一次性冻结「孤儿 / 无声明 / 既有 broken-link / 镜像失败对 / 测试失败名」五类名称级基线于 `test-evidence/`；判据为零新增（SC-004/005/007/010）。
5. 两顶帽子：命令副本经 `regen-command-copies.py`；两技能镜像经 `sync-mirrors.py --write`；M-10 基线为零漂移，判据为无新增。
