# Contract: 声明事实、接线、镜像、守卫与边界闭合（declaration-and-wiring）

**Feature**: 137-file-spacetime-coordinate → Feature 137 File Space-Time Coordinate（文件时空坐标）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-005, FR-008, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022
**SC 覆盖**: SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010
**载体**: `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]，owner）；`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]，fact）；`shared/declarations/contract.yaml`（122 行登记）；`scripts/python/path-time-positioning.py`（[[STR-003]]，engine）；`.specify/glossary.md`（术语词条）；`shared/definitions/framework-map.md`（3 行地图）；6 个守卫模块与 `.specify/features.md` / `.specify/features/137-file-spacetime-coordinate.md`。

本契约固定 Q-02 的声明与接线面：事实结构、contract 登记、owner 结构、术语与地图、接线最小集、守卫重编、镜像与范围闭合。封闭值域成员仍以 [[STR-002]] 为唯一机器 owner。

## 条款

- **C-38** (declaration fact in-place evolution with exact six-key statement): 事实 `shared/declarations/facts/path-time-positioning.yaml` MUST 原地保留事实键 `path-time-positioning`（[[STR-008]]）、`kind: mapping` 与顶层键 `{fact, kind, statement, consumers, former_carriers}`；`statement` 键集 MUST 精确为 6 键：`actions`（4 值）、`time_input_categories`（3 值）、`result_categories`（9 值：`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`）、`workspace_observations`（4 值）、`canonical_form_tokens`、`exit_codes`（`ok: 0` / `locator-failure: 1` / `input-error: 2`）；MUST NOT 含 `anchor_kinds` 或任何已移除类别。`canonical_form_tokens` 键集 MUST 精确为 2 键：`scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`（零转义闭集下无转义 token）；`consumers` 同步保持 7 项既有消费者；`former_carriers: []`。(FR-013; SC-002, SC-004, SC-005)

- **C-39** (contract.yaml registration unchanged at 122 lines): `shared/declarations/contract.yaml` MUST 保持恰好 122 行；第 122 行 MUST 原样保留 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`；MUST NOT 新增第二条登记行或改动既有行；既有 `declaration_facts` 消费者（`tests/contract/test_declaration_facts.py`、`test_structure_review_declarations.py`、`test_skill_delegation_surfaces_contract.py`）因 fact 键与行数不变而保持通过。(FR-013; SC-004, SC-005)

- **C-40** (fact and engine mirror projection): 事实框架源 `shared/declarations/facts/path-time-positioning.yaml` 与 `.specify/shared/declarations/facts/path-time-positioning.yaml` 镜像 MUST 经 `scripts/python/sync-mirrors.py` 生成并逐字节一致，MUST NOT 手改镜像；引擎框架源与 `.specify/scripts/python/path-time-positioning.py` 镜像同规则（strict 对）。(FR-019; SC-008)

- **C-41** (owner document in-place structure and single definition point): `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]）MUST 仍是唯一语义 owner（框架源 + `.specify/shared/` 镜像；不新建第二 owner），持有 11 个固定 H2 章节且顺序为：`## Owner Declaration(所有者声明)`、`## Definition and Components(定义与组成)`、`## Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)`、`## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)`、`## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)`、`## Time, Object and Repository Semantics(时间、对象与仓库语义)`、`## Resolution and Validation Semantics(解析与校验语义)`、`## Adjacent Concept Boundaries(相邻概念边界)`、`## Framework Surface Adoption Classification(框架面采用分类)`、`## Compatibility, Migration and Non-Goals(兼容、迁移与非目标)`、`## Declarations and Engine Pointers(声明事实与引擎指针)`。每章 MUST 承载实质内容并拥有：双语术语与定义、文件条目定位对象与规范文本形态三部分组成（协议前缀 + 文件路径 + Git 版本标识；结构化值恰为两键 `{filepath, hash}`、前缀由协议固定不是字段）、规范形态/零转义/路径安全/往返、已移除维度（anchor/selector/content_identity）与旧格式拒绝理由、时间/对象/仓库语义、四动作与封闭结果/退出码/只读确定性、相邻边界表、采用分类表、兼容/迁移/非目标、声明事实与引擎指针；其他位置 MUST 只按路径/节锚引用，MUST NOT 复述闭集、表格或判据。(FR-002, FR-005, FR-016; SC-001, SC-002, SC-007, SC-008)

- **C-42** (bilingual canonical term binding and aliases): 首选双语术语 MUST 逐字为 `文件时空坐标(File Space-Time Coordinate)`（[[STR-007]]）：中文核心 `文件时空坐标`、英文核心 `File Space-Time Coordinate`；owner 的 Owner Declaration 与定义章首处 MUST 双语并列给出该术语；可检索别名 MUST 至少登记「文件的时空坐标」、「时空坐标」、「coordinate」、「file spacetime coordinate」、「spacetime coordinate」、「file coordinate」；旧名 `Path-Time Positioning（文件路径的时空定位）` MUST 仅作框架特性历史名与来源，不作首选坐标术语；规范正文 MUST 使用首选术语，避免晦涩复合词作首选。(FR-003; SC-001, SC-008)

- **C-43** (supersession declaration, client neutrality and historical read-only): owner MUST 声明本坐标协议定义取代历史交付 `135-path-time-positioning` 的坐标协议定义，同时保留 135 为历史交付记录；该声明在 shipped 文本中 MUST 保持 client-neutral（不写字面 `Feature 137` / `Feature 135` / `.specify/specs/137-` / `.specify/features/137` 等模式；Feature 编号与档案只读细节留在本规格与 feature 载体）。`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 下全部 dated 制品/证据/journal/checkpoints MUST NOT 被修改或回溯改写；`.specify/features/135-path-time-positioning.md`、`.specify/features/136-sdd-loop-efficiency.md` 与 `.specify/features.md` 135/136 行的 `Status` MUST 保持 `Ready for Review`，不得回退或改写；137 只声明取代、不改写 135 历史。(FR-002, FR-014, FR-018; SC-005, SC-007)

- **C-44** (adjacent boundary table and adoption classification updated in place): owner 的相邻概念边界表 MUST 保留并更新为至少 14 行、覆盖 requirements `### 相邻概念边界判定` 的全部行类（普通文件路径/链接/docs `Source:`、`path#Heading` pinning 与 pin-audit、`path:line`、内容锚点/`[#<selector>]` 已移除、技能引用、证据指针/`evidenceRefs`、journal 指针、`commit:<sha>`/区间、依赖版本 pin、seal `pinned_commit`、状态脊 base commit、Anchor/Goal 定义、既有 `git rev-parse`/`git show <rev>:<path>`/`git blame` 用法、内容标识/摘要已移除），每行 MUST 给出概念、是否文件时空坐标、可判定判据、既有 owner 指针；采用分类表 MUST 保留 14 面类并更新为**定位文件而非文件内容**，活路径引用 vs 时间冻结引用判据与检验问句（「若目标文件后续变化，该陈述是否仍在陈述旧内容？」）及既有指针文法 MUST 保持不变；文件内部行/标题定位明确归相邻机制，本协议不越界、不复制。(FR-016, FR-005; SC-002, SC-007)

- **C-45** (glossary existing entry updated in place): `.specify/glossary.md` 既有 `Path-Time Positioning（文件路径的时空定位）` `proposed` 词条 MUST 原地更新为规范主术语 `文件时空坐标(File Space-Time Coordinate)`（[[STR-007]]），登记 FR-003 的可检索别名与定义，并指向唯一 owner [[STR-001]]；MUST NOT 新建第二条冲突词条或把旧复合名作为首选；更新遵循 `.specify/shared/workflow/glossary.md`（先 `detect-conflict`，无冲突直接写入；unattended 下 `origin=auto` / `status=proposed`，不使用 `user`/`confirmed`）。(FR-003, FR-015; SC-001, SC-008)

- **C-46** (framework-map three rows updated): `shared/definitions/framework-map.md` 的 owner/fact/engine 三行 MUST 更新为 [[STR-007]] 术语与 `file://<filepath>@<hash>` 描述、不再描述锚点/旧 `:` 形态；三列三行形态与既有路径 MUST 保留且可解析；行文本 MUST client-neutral；`.specify/shared/definitions/framework-map.md` 镜像由生成器同步且逐字节一致。(FR-015; SC-008)

- **C-47** (wiring minimal set measured classification): 对 16 个既有接线源（3 shared workflow：`shared/workflow/evidence-step.md`、`feature-integration.md`、`acceptance-hardening.md`；3 command templates：`templates/commands/implement.md`、`review.md`、`seal.md`；10 skills：`skills/internal/review-feature-quality/SKILL.md`、`skills/internal/review-sdd-process/SKILL.md`、`skills/internal/code-review/SKILL.md`、`skills/internal/implement-feature/SKILL.md`、`skills/internal/seal-artifact/SKILL.md`、`skills/internal/collect-evidence/SKILL.md`、`skills/internal/manage-features/SKILL.md`、`skills/internal/manage-history/SKILL.md`、`skills/internal/memory-record/SKILL.md`、`skills/external/sdd-loop-driver/SKILL.md`）的实测结果：全部为仅含 owner 路径指针或「时间冻结引用」抽象概念的指针句，零旧格式字面量（`<commit>:<path>`、`#line=`、`#heading=`、`#symbol=`）与零锚点描述，故 MUST 保持原样不改（改动集合为 0）；若任何接线源实测含旧格式字面量或锚点描述，则 MUST 同步为仅指向 owner 或新形态（本次实测无此类）。`skills/external/sdd-loop-driver/references/efficiency-model.md` 的 `git show <commit>:requirements.md` 是既有 git 用法（不属接线源），保持原样。MUST NOT 新增 `/speckit.*` 命令、技能、engine 或常驻 instructions 节；`templates/commands/` 与 per-tool 副本零改动。(FR-015; SC-005, SC-008)

- **C-48** (legacy rejection rationale, guard and mutation drill): 旧格式与 selector 形态一律 `invalid-locator`（退出 1）拒绝的裁决理由 MUST 记录在 owner 与 requirements：本能力刚合入（135 于 2026-12-22 合入、尚无历史持久坐标需要兼容），明确拒绝可避免两套格式并存造成混淆，是「不易混淆、易用」的关键；旧格式 `<40hex>:<path>`、带 `#line=3`/`#heading=`/`#symbol=` 的旧坐标、`file://...@<hash>#line=3` 与 `[#<selector>]` 形态 MUST 有正反守卫生成；至少一次具名变异演练 MUST 证明移除/反转关键规则（如放行旧格式或重新注入 selector 解析）使至少一条具名守卫转红，随后复原并转绿。(FR-008, FR-017; SC-002, SC-005, SC-006)

- **C-49** (six guard modules rewritten in place; test efficiency): 6 个既有守卫模块 `tests/contract/test_path_time_positioning_owner.py`、`test_path_time_positioning_grammar.py`、`test_path_time_positioning_engine.py`、`test_path_time_positioning_declarations.py`、`test_path_time_positioning_wiring.py` 与 `tests/integration/test_path_time_positioning_init.py` MUST 原地更新（不新建第二套守卫、不删除/跳过/放宽既有断言）并覆盖：首选双语术语/owner 结构（11 章、14 行边界表、14 行采用表、单定义点）、`file://<filepath>@<hash>` 文法与 last-`@` 切分、零转义字面路径与往返、selector 形态与旧格式 `invalid-locator` 拒绝、`format` 限制、9 类结果与退出码、时间/仓库/工作区观察、只读确定性、事实更新（`statement` 6 键 + `canonical_form_tokens` 2 键）与 `contract.yaml` 122 行、镜像与接线；每类 MUST 有正反 fixture。测试 MUST 经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行，单节点/单文件用 `--serial`、一般小集用 `--workers 4`；本 plan 阶段为 docs-only，E3 `plan.jsonl` 记 `not-run-docs-only`，MUST NOT 在 plan 阶段运行 `--full` 或测试套件。(FR-017; SC-006)

- **C-50** (declaration consumer guards remain satisfied without modification): 既有声明消费者守卫的钉值 MUST 在本次演进后无须修改即保持通过：`tests/contract/test_declaration_facts.py` 的 `POST_135_FACT_KEYS = {"path-time-positioning"}` 仍为精确键集成员；`tests/contract/test_structure_review_declarations.py` 的 `contract.yaml` 末行与 `allowed_post_baseline` 集合仍成立；`tests/contract/test_skill_delegation_surfaces_contract.py` 的 `len(lines) == 122` 与末行断言仍成立；`tests/contract/test_path_time_positioning_declarations.py` 作为本特性守卫按 C-49 重钉其 `STATEMENT_KEYS`/`CANONICAL_FORM_TOKENS`/`RESULT_CATEGORIES` 常量。(FR-013, FR-017; SC-004, SC-006)

- **C-51** (mirror sync, docs-sync evaluation and writing discipline): 框架源改动 MUST 先落 `shared/` 与 `scripts/`，`.specify/shared/` 与 `.specify/scripts/python/` 镜像经 `scripts/python/sync-mirrors.py` 生成，`--check` 相对编辑前基线（rc 0）无 NEW drift 且逐字节一致，MUST NOT 手改镜像；新写/修改的规范正文 MUST 遵守 One Source of Truth、Bilingual Expression、User-Facing Comprehension、Closed-Set Claims（可判定）、client-neutral 与 Directory Governance；docs-sync 评估 MUST 执行且不复制规则正文；MUST NOT 新增未授权常驻 instructions 节；MUST NOT 复制 owner 闭集或判据到其他面。(FR-019; SC-008)

- **C-52** (reuse-first, zero second stack, scope closure and lifecycle): 本特性 MUST 原地更新既有唯一交付面（owner、fact、engine、6 守卫、glossary、framework-map 三行）并保留 16 个纯指针接线源；MUST NOT 并置第二套协议/owner/fact/engine/存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/第三方依赖/新 `/speckit.*` 命令/技能/强制门；既有 owner（pinning 与 `path#Heading`、pin-audit、evidence/`evidenceRefs`、journal 指针文法、seal `pinned_commit`、skill-reference、docs `Source:` pointer、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer/journal）语义与格式 MUST 保持不变；`requirements.md` 的 `**Input**` MUST 逐字保留（195 字符 / UTF-8 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`）且 requirements 阶段制品与证据不被本阶段改写；资源与范围闭合 MUST 以 plan Expected Artifact Set 具名成员与 requirements SC-009 允许差异集判定（允许集外变更路径数 0；无 push、无切分支、既有脏文件未提交未还原）；Feature 137 两载体（`.specify/features.md` 137 行与 `.specify/features/137-file-spacetime-coordinate.md`）MUST 同趟 `Draft → Planned`、`Total Features` 保持 130、`Last Updated` 同趟更新，`/speckit.plan` MUST NOT 落 `Implemented`；135/136 两载体状态不动。(FR-001, FR-014, FR-018, FR-020, FR-021, FR-022; SC-005, SC-007, SC-009, SC-010)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-38 | FR-013 | SC-002, SC-004, SC-005 | fact 6 键/2 token 键/9 类别/无 anchor_kinds 断言 |
| C-39 | FR-013 | SC-004, SC-005 | contract.yaml 122 行/末行不变断言 |
| C-40 | FR-019 | SC-008 | fact/engine 镜像 byte-identical 断言 |
| C-41 | FR-002, FR-005, FR-016 | SC-001, SC-002, SC-007, SC-008 | owner 11 章/单定义点/结构断言 |
| C-42 | FR-003 | SC-001, SC-008 | 双语术语/别名断言 |
| C-43 | FR-002, FR-014, FR-018 | SC-005, SC-007 | 取代声明/client-neutral/历史只读断言 |
| C-44 | FR-016, FR-005 | SC-002, SC-007 | 14 行边界表/14 面采用表断言 |
| C-45 | FR-003, FR-015 | SC-001, SC-008 | glossary 原地更新/无第二词条断言 |
| C-46 | FR-015 | SC-008 | framework-map 3 行更新/路径解析断言 |
| C-47 | FR-015 | SC-005, SC-008 | 16 源纯指针零改动实测断言 |
| C-48 | FR-008, FR-017 | SC-002, SC-005, SC-006 | 旧格式/selector 拒绝理由/变异演练断言 |
| C-49 | FR-017 | SC-006 | 6 守卫重编/唯一入口/E3 断言 |
| C-50 | FR-013, FR-017 | SC-004, SC-006 | 声明消费者守卫不变断言 |
| C-51 | FR-019 | SC-008 | 镜像零漂移/docs-sync/client-neutral 断言 |
| C-52 | FR-001, FR-014, FR-018, FR-020, FR-021, FR-022 | SC-005, SC-007, SC-009, SC-010 | 复用-first/零第二套/范围闭合/生命周期断言 |
