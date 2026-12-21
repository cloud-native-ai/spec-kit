# Research — 134-skill-delegation（Phase 0：调研裁决与实测证据）

**Spec**: `.specify/specs/134-skill-delegation/requirements.md`（34 FR / 10 SC / 15 Shared Strings / 16 Assumptions；Clarifications 11 条已裁决）
**Date**: 2026-12-21
**Authority**: `requirements.md`（含 A-01…A-16 与 § Clarifications 2026-12-21）是需求终态权威；本文件把 Q-02 留归 plan 的载体/旗标/识别器裁定与全部落点裁决钉死。

## 1. Measured Evidence（2026-12-21，worktree `134-skill-delegation` 实测；原始读数见 `test-evidence/research-measurements.txt`）

### M-01 — 技能与 owner 规模

- 技能两层实测：`skills/external/` 18 个目录、`skills/internal/` 43 个目录（共 61 个技能，均带 `SKILL.md`）。
- 声明事实层实测：`shared/declarations/facts/` 51 个 `*.yaml`；`shared/declarations/contract.yaml` 120 行，末行为 `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`（131 append-only 先例）。
- 8 个回填技能的 H2 尾部实测（均为 `## Wrap-up` 收尾；计划在 `## Wrap-up` 之前插入 `## Delegation Declaration`）：manage-instructions（448 行；`## Programmatic Contract` → `## Wrap-up`）、manage-todo（335 行；同上）、research-feature（158 行；同上）、sdd-loop-driver（292 行；`## Default Response` → `## Wrap-up`）、sdd-project-setup（142 行；同上）、sdd-house-keeping（159 行；同上）、humanize-conclusion（138 行；同上）、coaching-skills（335 行；同上）。
- 接入面实测：`skills/external/create-skills/references/skill-creation-quality-checklist.md`（3786 B）在位；`improve-skills/SKILL.md` 含 `## Quality Checklist`（line 83）；`run-skills/SKILL.md` 含 `## Workflow` § 3 执行 / § 4 Runtime-mode 门控 / `## Boundaries` / `## Programmatic Contract`；`run-agent/SKILL.md` 的 anti-nesting 块标记在 lines 299 / 310（`**Anti-nesting obligation` → `**Pre-dispatch probe`）与 `**Scope boundary` line 337。
- 共享指南双身份实测：`templates/skills.md` ≡ `.specify/skills.md` ≡ `.specify/templates/skills.md`（`diff -q` 均一致）；`templates/skills.md` 的 H2：`## Where skills live` / `## Discovery — no registration table` / `## Creating & improving` / `## Mirrors (Spec Kit development repositories only)`。

### M-02 — 镜像对子与基线

- `python3 scripts/python/sync-mirrors.py --check` → rc 0：`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540 files）、`skills/internal/ == .specify/skills/internal/`（163 files）、`agents/ == .specify/agents/templates/`（20 files）、`scripts/ == .specify/scripts/`（144 files）、`shared/ == .specify/shared/`（148 files）均 byte-identical；6 条 projection 检查 ok；per-tool command copies 全匹配。
- `MIRROR_PAIRS`（`scripts/python/sync-mirrors.py` line 93）：`templates → .specify/templates`（排除 `commands`）、`skills/external → .specify/skills`（扁平，排除 `site`/`internal`）、`skills/internal → .specify/skills/internal`、`agents → .specify/agents/templates`、`scripts → .specify/scripts`（strict）、`shared → .specify/shared`。`scripts/python/skill-delegation-check.py` 将进入 `scripts` 对（strict，需与镜像 byte-identical 且不得触发 projection 例外）；`shared/definitions/skill-delegation-definitions.md` 与 `shared/declarations/facts/skill-delegation.yaml` 进入 `shared` 对。
- 特殊双写面（057 教训）：`templates/skills.md` 同时存在两个下游面——`sync-mirrors.py` 的 `.specify/templates/skills.md` 镜像与手动双写的 `.specify/skills.md`（`test_run_skills_wiring.py::test_c4_guide_exception_and_fallback_dual_write` 断言两者 byte-identical）。Mirror Obligations 必须分列两行。
- 既有声明层测试链：`tests/contract/test_declaration_facts.py` 以 `POST_094/105/110/131/132_FACT_KEYS` 并集断言 `contract.yaml` 键集合；`tests/contract/test_structure_review_declarations.py` 断言 131 登记行是 `contract.yaml` 最后一行且 `allowed_post_baseline` 精确集合。这两处是新增 `skill-delegation` 键的受钉宿主（见 Fact Impact Sweep）。

### M-03 — 校验器载体候选与先例

- 候选既有只读检查器：`scripts/python/surface-interface-check.py`（skills/commands 表面分类；封闭 8 类 finding 与 `--action check|inventory|lookup` 被 `tests/contract/test_surface_interface_contract.py` / `test_surface_interface_declarations.py` 钉住）、`scripts/python/pin-audit.py`（pin 声明；读 4 份 pinning 事实）、`scripts/python/structure-review-check.py`（读 `pre-action-structure-review` 事实）、`scripts/python/harness-triple-check.py`（声明层完整性）。均无 `## Delegation Declaration` 解析或技能间执行引用审计能力；扩展任一会改变其被钉闭集/CLI 语义。
- 只读检查器先例（`surface-interface-check.py`）：`--action` + `--repo` + `--format text|json`；`script_interface_cli` 的 `configure_parser`/`VersionAction`（或等价 `guard_argv`）；退出码 0/1/2；零写盘。`declaration_reader.py` 提供 `load_fact(repo, slug)`、`find_repo`、`absent_label` 与统一 `DeclarationError`；缺/坏条目即降级标签 + 调用方 exit 2。
- `scripts/python/script_interface_cli.py` 的规则常量（`LABELS=(usage, options, side-effects, exit-codes)` 等）与 read-only 可选旗标约定：新校验器为可执行只读脚本，按 FR-025 主动遵守 `-h/--help`、`--version`（单行 `<script> <version>`）与未声明选项非零退出。

### M-04 — 闭环执行引用识别器的实测语料（plan 设计的依据）

- 在 61 个技能 `SKILL.md` 上对「句内（`。`/`；`/`;`/句末 `.`/`!`/`?` 分隔、反引号内不切分）出现：单个反引号引用可归一化为 `skill` 目标（排除自身与 `run-skills`）+ 闭合执行指令词（`delegate/delegates/delegated/delegation`、`invoke/invokes/invoked`、`dispatch/dispatches/dispatched`、`apply/applies/applied`、`call/calls/called`、`execute/executes/executed`、`委派`/`委托`/`调用`/`派发`/`驱动`/`执行`）+ 指针/软交接/被动/否定/runner 排除标记（见 § R-08）的原型扫描：
  - 仅 `SKILL.md` 正文：**7 条命中，全部落入 A-11 已声明集（0 条未声明）**（coaching-skills:247→improve-skills；manage-todo:306→memory-record；sdd-house-keeping:92→run-agent；sdd-loop-driver:198→create-agent、:199→run-agent、:233→create-agent、:254→run-agent）。
  - 若把 `references/**/*.md` 一同纳入：额外 9 条噪声/候选（软交接/边界说明/路径约定/承载责任列举等；完整列表与可复算脚本见 `test-evidence/m04-audit-probe.txt`），其中数条按 FR-004 边界表本就不是委派（如 setup→housekeeping 软交接、run-agent 承载责任列举）。
  - 结论（→ R-08）：审计扫描面闭合为 `SKILL.md` 正文；词表与排除标记全部落声明事实并由校验器读取。
- 反向样本核对：规范执行句（`Delegate the bounded task to \`beta\` skill.` / `Invoke \`gamma\` ...` / `派发到 \`theta\` 执行采集` / `委派 \`kappa\` 完成审阅`）在 plan 原型中判为目标；阅读指针、软交接、否定、被动、runner 句在最后一轮排除规则加入后被排除（夹具断言由 `tests/contract/test_skill_delegation_validator_contract.py` 的 C-44/S-7/S-8 在 implement 阶段钉住；plan 阶段的语料对比输出见 `test-evidence/m04-audit-probe.txt`）。

### M-05 — 技能引用归一化 owner 的边界张力（实测）

- `shared/definitions/skill-reference-definitions.md` 拥有接受形式（6 行）与 NP-1…NP-8 归一化 + 四类失败语义；其 `§ Boundary`（line 125）写明：「The only executable form of this grammar is a test-only implementation under `tests/`, never under `scripts/`, never a gate.」
- 现状：唯一实现是 `tests/contract/skill_reference_matrix.py`（test-only），`tests/contract/test_skill_reference_grammar.py` 钉 owner 文本，`tests/contract/test_skill_reference_consumers.py` 钉五个消费者各恰一处引用 owner 源路径、并扫描所有 `SKILL.md` 禁止复述 NP-* 字面量与失败类名/判据字面量。
- requirements FR-025 与 Clarifications Q 明确要求校验器「按既有技能引用语法归一化：按 `skill-reference-definitions.md` 接受形式与 NP-2…NP-8 归一化为 `skill` 结果；`command-surface` 或归一化失败同按 [[STR-011]] 处理」。与 owner § Boundary 构成跨 owner 张力 → 记为 Decision Tension T-002（按 requirements 执行并在本 plan 披露）。
- 对编辑的约束（测试实测）：`tests/contract/test_skill_reference_consumers.py` 要求五个消费者技能（run-skills / create-skills / improve-skills / merge-skills / coaching-skills）各恰含 1 处 `shared/definitions/skill-reference-definitions.md`（实测当前各 1 处）；任何新增接线不得再引用该 owner 路径，也不得在 `SKILL.md` 写入 `NP-1…NP-8`、失败类名表行或三条判据字面量。

### M-06 — 既有守卫与受钉面（Fact Impact Sweep 的候选域）

- H2 骨架精确相等钉值（3 个 sdd 技能回填声明前须同趟重钉）：`tests/contract/test_sdd_loop_driver_skill.py::PINNED_H2_SECTIONS`（line 28）、`tests/contract/test_non_regression_070.py::PREDECESSOR_H2_SECTIONS` + `test_skill_sections_are_additive_only`（lines 285/313）、`tests/contract/test_sdd_project_setup_skill.py::PINNED_H2`（line 22）、`tests/contract/test_sdd_house_keeping_skill.py::PINNED_H2`（line 13）。
- `contract.yaml` 键集合/尾行钉值：`tests/contract/test_declaration_facts.py`（lines 74/82/478 等价位并集）与 `tests/contract/test_structure_review_declarations.py`（lines 275/287-294，且 line 310 要求 `POST_110_FACT_KEYS | POST_131_FACT_KEYS` 邻接仍在）。
- 反嵌套治理钉值：`tests/contract/test_sdd_invocation_governance.py`（三原禁逐字保留 line 250-262；新三禁令全源唯一 line 281-292；probe 区 lines 84-85/164-171）；`tests/contract/test_agents_run_skill_wiring.py:211-213`（三原禁在 run-agent 正文存在）；`tests/contract/test_role_transition_payload.py:217-223`（run-agent 的 `**Anti-nesting obligation` → `**Pre-dispatch probe` 块须含 `driver/loop skill`/`load any skill`/`loop logic`/`subagent-definitions.md`）。
- 技能模板/脚手架/接入面既有钉值（均只要求既有内容保留，新增指针为 additive）：`test_stateful_skill_surfaces.py`（create-skills Steps 2/3/6/8、improve-skills Workflow、run-skills § 3 与 Boundaries 保留 stateful 指针与保留/吞掉/伪造字样）、`test_portable_skill_creation.py`（模板无 Tools 小节、保留 Resources 小节）、`test_surface_interface_contract.py`（模板保留 classification）、`test_runtime_mode_gate.py`（模板 Feedback runtime-mode 门）、`test_shared_reference_rewrite.py`（模板/技能路径形态；技能须 `.specify/shared/...`，模板用 `shared/...`）、`test_stateful_skill_attribute.py:255`（脚手架脚本不得含 `stateful`）。
- 客户端中性：`tests/contract/test_shipped_surface_client_neutrality.py` 扫描 `templates/ shared/ skills/ agents/`，禁用 `Feature \d{3}`、`\.specify/specs/\d{3}-`、`\.specify/features/\d{3}`、`(req|requirement) \d{3}`；新 owner 页、fact、framework-map 行、模板、技能正文均须客户端中性（不写 Feature 134 / 本线 spec 路径）。
- 既有基线红项（133 冻结失败名基线 285 行）：`tests/contract/test_expression_compatibility.py` 的 7 个用例（含 `test_c5_non_wiring_files_keep_their_frozen_hashes`）在基线中已红；本特性触碰的 manifest 文件（sdd-loop-driver / sdd-project-setup / manage-instructions / manage-todo / research-feature / run-agent / run-skills / create-skills / improve-skills 的 SKILL.md）不产生新失败名的前提是基线集合不变（仍为这 7 名）。
- 预算：`humanize-conclusion/SKILL.md` 实测 `est_tokens_controllable=4121 / budget_tokens=5000`（`skill-shape.py --json`，verdict pass）；新增 4 行声明约 +60–90 tokens，余量充足。

### M-07 — 依赖特性的继承抽取读数（供 plan § Inherited Blockers）

- 依赖集（按 requirements § Inherited Blockers 候选）：028 Feedback / 058 sdd-loop-driver / 095 Super Agent Role / 122 Super↔Sub Channel / 131 Pre-Action Structure Review。
- 五个详情文件均无 `## Deferred` 节（`grep -n "^## Deferred"` 零命中）。
- 五个 `verification.md` 的待处置抽取行（`SC-NNN_status=blocked|deferred|partial` 或非空 `deferred_tasks=`）：`058:SC-001_status`…`058:SC-008_status`（partial ×8）+ `058:deferred_tasks`（`T031`）；`122:deferred_tasks`（`T051`）；`028`/`095`/`131` 零行（028 全 pass 且 `deferred_tasks=` 为空；095 全 pass 且 `deferred_tasks=none`；131 全 pass）。合计 10 条抽取行；plan 表需逐条处置。

### M-08 — 声明事实与登记先例

- 131 的 `pre-action-structure-review.yaml`：`kind: mapping` + `statement` 嵌套映射/序列（block-subset/v1 合法），登记在 `contract.yaml` 末尾 flat-key 行；131 测试以 `declaration_reader.parse_subset` 与 forbidden-literal 扫描钉值。
- 132 的 fact 均为 `closed-set` 形态、登记为 4 个 flat-key 行；`test_structure_review_declarations.py` 把登记尾行与 `allowed_post_baseline` 集合钉为精确值 → 新增 134 键必须同趟重钉并为披露项。
- `declaration_reader.load_fact` 要求 fact 的 mandatory keys：`fact` / `kind` / `statement` / `consumers` / `former_carriers`（`required_fact_keys`，见 `shared/declarations/contract.yaml`）；`note` 可选。

### M-09 — 门与基线读数（plan 开工前）

- `validate-requirements.py .specify/specs/134-skill-delegation/requirements.md` → clarifications 后 `status: ok`，0 error / 0 warning（464 lines / 44 definition rows / 15 shared strings）— 本阶段 requirements 不改，复跑记入 `test-evidence/plan-gates.txt`。
- `pre-analyze-check.py --stage requirements --repo .` → `decision=pass errors=0 advisories=9`（均为计划交付缺失路径 missing-path）。
- `flow-class-check.py --action lookup --unit-id "spec:134-skill-delegation"` → `flow_class=execution / flow_type=- / source=declaration`。
- 分支 `134-skill-delegation`，HEAD `00357b04b`（checkpoint 02）；feature base `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`。

### M-10 — 其他框架后处理 owner 锚点（只读，零改动）

- `shared/workflow/feedback-step.md` lines 150-152 § Nesting rule；`templates/commands/review.md:164` 四单元先例；`skills/external/sdd-loop-driver/references/stage-prompts.md` lines 65-70 只读阶段记账例外与 `WRAPUP-DEFERRED: <原因>`；`run-determination.py`（simple-unit / duplicate）、`feedback-utils.py`（同键 duplicate 不写第二条）、`exec-quant.py`（unit_types 四值、同键 duplicate 提示不写重复）；`shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End；`shared/workflow/artifact-commit-step.md` § Close-out；`skills/external/sdd-loop-driver/references/nested-invocation.md`；`shared/workflow/objective-analysis-gate.md`。
- `shared/definitions/pre-action-structure-review-definitions.md:37` 的未落地 `delegation-reuse carrier` 仅此一处文本提及（clarify Q-04）：本特性不修改该文件、不引用不依赖。

## 2. Decisions（R-01…R-12）

### R-01 校验器载体：新增单用途只读脚本 `scripts/python/skill-delegation-check.py`（而非扩展现有检查器）

- **Decision**: 新建 `scripts/python/skill-delegation-check.py`（框架源）+ `.specify/scripts/python/skill-delegation-check.py`（镜像，经 `sync-mirrors.py --write --only scripts/python/skill-delegation-check.py`），仅标准库、Python ≥3.8、只读零写盘、确定性；CLI `--action check [--repo <root>] [--format text|json]`；`-h/--help`、`--version` 与未声明选项拒绝复用 `scripts/python/script_interface_cli.py`（`configure_parser`/`VersionAction` 或等价模式）；退出码 0 合法 / 1 违规 / 2 输入错误；finding 排序 `(path, line, code, skill)`；JSON 信封 `schema_version=1 / action="check" / tree_mode / verdict / skills_checked / findings[] / fact`。树模式：有 `skills/external` 或 `skills/internal` 为 `framework-source`，否则有 `.specify/skills` 为 `client-install`，否则 exit 2。事实缺失/损坏经 `declaration_reader` 降级标签 + exit 2。
- **Rejected**: 扩展 `surface-interface-check.py`（其封闭 8 类 finding 与 `check|inventory|lookup` 动作被 113 契约测试精确钉住；加入 7 类声明/审计 finding 会改写其闭集与语义）、扩展 `pin-audit.py` / `structure-review-check.py`（域不同，会稀释各自语义边界）；不加第二应用（违反 FR-025/FR-032）。
- 记录为 `session-bound` 之外的普通取舍；见 Decision Tension T-001。

### R-02 声明事实内容：唯一最小 mapping 事实 `shared/declarations/facts/skill-delegation.yaml`

- **Decision**: `fact: skill-delegation`，`kind: mapping`，`statement` 恰含 5 个键（全部是校验器判决路径上的机器读封闭值域）：
  1. `finding_labels`（7 值）：`delegation-cycle`、`undeclared-delegation-target`、`unresolvable-delegation-target`、`duplicate-delegation-target`、`forbidden-delegation-target`、`empty-delegation-condition`、`malformed-delegation-declaration`。
  2. `declaration_grammar`（mapping）：`heading`（`## Delegation Declaration`）、`item_prefix`（`- `）、`separator`（空格 + U+2014 + 空格）、`target_delimiter`（反引号）。
  3. `driver_loop_targets`（初值仅 `sdd-loop-driver`；机器读单一真源；扩员修订该 fact + 同步守卫，owner 页只留含义与指针）。
  4. `execution_context_verbs`（闭合词表：`delegate/delegates/delegated/delegation/invoke/invokes/invoked/dispatch/dispatches/dispatched/apply/applies/applied/call/calls/called/execute/executes/executed/委派/委托/调用/派发/驱动/执行`）。
  5. `audit_exclusion_markers`（mapping 五组：`pointer` / `handoff` / `inbound` / `negation` / `runner`，精确成员见 data-model V-12 与契约 C-41）。
  `consumers`: `scripts/python/skill-delegation-check.py`、`tests/contract/test_skill_delegation_validator_contract.py`；`former_carriers: []`。
- 登记：`shared/declarations/contract.yaml` 末尾 append-only 追加 `skill-delegation: shared/declarations/facts/skill-delegation.yaml`（保持 131 行仍在前、不头插），并更新两处被钉守卫（`test_declaration_facts.py` 加 `POST_134_FACT_KEYS`，`test_structure_review_declarations.py` 重钉尾行与 `allowed_post_baseline`）。
- **Rejected**: 把形态取值 / 内联理由码 / 深度上限放进 fact（clarify 明确不落 fact；由 owner 页 + Shared Strings + 守卫钉住）；把 finding 码/词表留作脚本内字面量（违反 FR-032 单一机器值域 owner 与「源码不内嵌第二份字面量」）。

### R-03 声明文法语义与解析规则（钉死实现细节）

- **Decision**: 扫描 `SKILL.md` 正文（跳过 frontmatter、围栏代码块、HTML 注释）；H2 行去尾空白后精确等于 `declaration_grammar.heading` 才是声明节；出现 2 节及以上 → `malformed-delegation-declaration`（detail 点名重复节）。节体自标题到下一个同级或更高级标题（H1/H2）。节体仅空行/HTML 注释或节缺席 → 不委派。其余行逐行为条目：必须以 `- ` 开头，随后恰一对单反引号包裹单个非空 raw 目标，再是分隔符 ` — `（空格 + U+2014 + 空格），其后的条件文本 `strip()` 后非空；否则 `malformed-delegation-declaration`（空条件命中 `empty-delegation-condition` 优先于 malformed）。条目行无法匹配完整形状（缺前缀/缺反括号/缺分隔）→ `malformed-delegation-declaration`；形状成立但条件为空 → `empty-delegation-condition`。
- 目标归一化（声明语境，invocation）：按 `skill-reference-definitions.md` 接受形式与 NP-2…NP-8（引号剥离、`skill:`、`@`/`/`、`SKILL.md`/尾 `/`、channel、hit-test 两遍大小写规则、`dual-layer` 失败）；结果须为 `skill`（name 或 path+layer）；`command-surface`、归一化失败或占位（含 `<`/`>`）→ `unresolvable-delegation-target`。同一声明内归一化目标重复 → `duplicate-delegation-target`（第二处及以后各报一次）。目标在 `driver_loop_targets` → `forbidden-delegation-target`。目标 == 自身技能或声明图中目标可达回自身（静态环/祖先）→ `delegation-cycle`（每条环边一 finding，detail 给出环路径）。
- 深度（`delegation-depth-exceeded`）是运行时拒绝理由，不是静态校验 finding；条件为自由文本，校验器不做静态真值判定。
- **Rejected**: 允许多行/复合目标条目（clarify A-06 钉死一行一目标）；把空/坏节判为错误（clarify 明定缺席/空=不委派）。

### R-04 闭环未声明审计（识别器与排除边界）

- **Decision**: 扫描面 = 每个技能的 `SKILL.md` 正文（不含 frontmatter、围栏代码、HTML 注释、`## Delegation Declaration` 节、`## Programmatic Contract` 节）；候选引用 = 单个反引号 span 的 raw 内容归一化为 `skill` 且目标 ≠ 自身技能、≠ `run-skills`；上下文 = 该 span 所在句（按 `。`/`；`/`;` 与反引号外句末 `.`/`!`/`?` 切分）内出现 `execution_context_verbs` 任一闭合词；排除（任一命中即整句不判）：指针标记组、软交接标记组、被动/入向组、否定组、runner/命令面回退组（`run-skills`、命令面回退）。命中且目标未在源技能声明节归一化目标集中 → `undeclared-delegation-target`。`references/**/*.md` 不在审计扫描面（支持材料；声明仍由 `SKILL.md` 承载）。
- **Rejected**: 把 references 纳入审计（实测 9 条噪声/候选，含软交接与边界说明误报，迫使扩写排除清单或超额回填；`test-evidence/m04-audit-probe.txt`）；仅按行共现不做句级切分（长行多句会串场误报，见 M-04）。
- 记录为 Decision Tension T-003。

### R-05 形态/理由码/深度：owner 页声明，不落 fact

- **Decision**: [[STR-002]]/[[STR-003]] 与 [[STR-004]]/[[STR-005]]/[[STR-006]]、深度上限 2、`delegation-cycle`/`delegation-depth-exceeded` 的语义在 owner 页 `shared/definitions/skill-delegation-definitions.md` 单一声明；Shared Strings 表与守卫测试钉字面量；不重复落 fact（clarify 明确）。
- **Rejected**: 三段都塞进 fact（与 clarify 裁决冲突且 fact 非「最小」）。

### R-06 落点与接线（复用-first，最小指针）

- **Decision**（与 A-12 对齐）：新增 3 个共享根交付源——`shared/definitions/skill-delegation-definitions.md`、`shared/declarations/facts/skill-delegation.yaml`、`scripts/python/skill-delegation-check.py`；编辑 13 个共享根源文件——`shared/declarations/contract.yaml`（append 1 行）、`shared/definitions/subagent-definitions.md`（§ Dispatch-Time Governance Obligation 仅追加 allowance 句，原三禁逐字保留）、`shared/definitions/framework-map.md`（+3 行）、`skills/internal/run-agent/SKILL.md`（anti-nesting 块同句 + 指针）、`templates/skills-template.md`（注释指针，无活动节）、`scripts/bash/create-new-skill.sh`（指针注释，脚手架缺省无声明）、`templates/skills.md`（+1 指针句；双写 `.specify/skills.md` 与镜像 `.specify/templates/skills.md`）、`skills/external/create-skills/SKILL.md`（创建步 + 清单指针）、`skills/external/create-skills/references/skill-creation-quality-checklist.md`（+1 项）、`skills/external/improve-skills/SKILL.md`（质量清单/工作流 +1 指针）、`skills/internal/run-skills/SKILL.md`（+1 指针句）、`docs/reference/skills/specification.md`（+1 段指针）、8 个回填技能 `SKILL.md`（仅新增 `## Delegation Declaration` 节，位于 `## Wrap-up` 之前；其余正文零改动）。其余既有 owner 文档零改动（含 `superagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md`、131 owner 文档）。所有镜像由 `sync-mirrors.py --write` 生成。
- **Rejected**: 给 `superagent-definitions.md` 加指针（clarify 裁定不改写）；给 instructions 增常驻节（A-12 明确避免触碰指令字节预算守卫）；修改 131 owner；给回填技能改写原正文措辞（只加节，最小化守卫面）。

### R-07 回填声明内容（8 技能 / 11 边）与位置

- **Decision**: 每条目一行、裸技能名（不写 `SKILL.md` 路径，避免 humanize `SKILL.md` 计数与消费者 exact-one owner 路径守卫）、条件为非空自由文本（见契约 C-47 的精确字面量表）。插入位置统一为 `## Wrap-up` 紧邻之前（8 个技能均满足）；3 个 sdd 技能的 H2 钉值测试同趟重钉。
- **Rejected**: 把声明放在 `## Default Response` 之前（位置不统一、钉值重钉面更大）；在条件文本引用 owner 路径（会触发消费者 exact-one 守卫）。

### R-08 审计识别器闭合词表与排除标记（全部落 fact）

- **Decision**: `execution_context_verbs` 与 `audit_exclusion_markers` 的成员逐一钉在 fact（data-model V-11 / V-12 与契约 C-40 / C-41）；校验器从 `declaration_reader.load_fact` 读取，不在源码内嵌第二份字面量（守卫以 AST/字符串常量扫描断言 fact 成员不出现在引擎字面量）。
- **Rejected**: 把词表放脚本常量（违反 FR-032 单一事实 owner；改动需改脚本）；用开放 NLP 判定（不可判定、不可复现）。

### R-09 模板/脚手架「缺省无声明」

- **Decision**: `templates/skills-template.md` 在 frontmatter 后的注释区新增 `<!-- OPTIONAL ... ## Delegation Declaration ... .specify/shared/definitions/skill-delegation-definitions.md ... -->` 指针（HTML 注释，非活动 H2 节；安装态路径）；`scripts/bash/create-new-skill.sh` 头部加一行注释指针（同一安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md`；不写 `stateful`，不动 `--help`/JSON 契约）；脚手架输出（模板渲染）保留注释指针但不含活动 `## Delegation Declaration` 节；守卫以渲染后扫描未注释 H2 行断言缺省无声明，并断言两处指针存在。
- **Rejected**: 在模板中放一个空 `## Delegation Declaration` 节（「脚手架产物缺省无声明」要求缺省无活动节；空节也会进 H2 钉值面）；改动脚本参数/输出契约。

### R-10 后处理归属：零新机制、指针引用既有 owner

- **Decision**: owner 页 `## Post-Processing Ownership` 逐条按指针引用既有 owner（`feedback-step.md` § Nesting rule、`run-determination.py`/`feedback-utils.py`/`exec-quant.py` 既有域与去重、`review.md` 四单元先例、`stage-prompts.md` 只读记账例外与 `WRAPUP-DEFERRED`、`stateful-skill-definitions.md` STATE-SYNC、`artifact-commit-step.md` closeout、`nested-invocation.md`、`objective-analysis-gate.md`、131 owner 分属记录类）；不复制闭集/不改引擎 schema；守卫以既有引擎在临时 store 的重复/`simple-unit` 读数回归 + 文档指针锚点断言。
- **Rejected**: 新增 `delegation` 记录类型/对账器/第二账本（FR-027/028/029/031 明确禁止）。

### R-11 守卫组合与变异演练

- **Decision**: 4 个新守卫模块——`tests/contract/test_skill_delegation_owner_contract.py`、`tests/contract/test_skill_delegation_validator_contract.py`、`tests/contract/test_skill_delegation_surfaces_contract.py`、`tests/integration/test_skill_delegation_postprocessing.py`；6 个既有测试文件重钉/同趟扩展（见 EAS 与 Fact Impact Sweep）；全部经 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <paths>` 运行。变异演练至少两项：① 从校验器移除 `forbidden-delegation-target` 判决 → validator 守卫转红后复原；② 删去 `sdd-loop-driver` 声明中 `run-agent` 条目 → 回填审计零错误守卫转红后复原（另加 ③ 删 `subagent-definitions.md` allowance 句 → 边界守卫转红，可选）。失败名基线冻结：implement 阶段以 feature base + 相关套件采集并证明 `comm -13` 为空（EP-005）。
- **Rejected**: 改 runner 参数/跳过既有断言；把变异演练写成只读文档不实际红跑。

### R-12 plan 阶段测试预算与证据

- **Decision**: 本阶段只写设计制品、注册表记录与证据文件；无实现/测试路径改动 → `targeted-set-v1` 判 docs-only，E3 `stage-status` 行记 `status=not-run-docs-only`（六缩减字段，`test-evidence/plan.jsonl`）；运行确定性门（`validate-requirements.py` 复跑、`pre-analyze-check --stage plan`、`validate-decision-tensions.py`、`clause_extract.py`、`overlap-check.py`、`sync-mirrors.py --check`）并落 `test-evidence/plan-gates.txt`；同作者审计两席按 `objective-analysis-gate.md` 委派 fresh-context 只读子代理（Scope A：宪法/落点/范围闭合；Scope B：契约-数据模型-快查一致性/模板完整性），结果落 `test-evidence/plan-audit.md`。
- **Rejected**: 以「docs-only 阶段」为由跳过确定性门或同作者审计（SC-008/FR-033 要求阶段门读数且文档型阶段仍须落 E3 与审计）；或在本阶段实际运行 pytest/新增守卫（无实现面可测，且违背 docs-only 预算 `not-run-docs-only`）。

## 3. Unknowns

无未决澄清项（requirements `marker-count` pass，0 个 `[NEEDS CLARIFICATION]`）；Q-02 三个归 plan 的子项（载体/CLI 与输出格式/识别器词表）已由 R-01、R-03、R-04、R-08 裁定。
