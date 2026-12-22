# Feature Detail: Path-Time Positioning（文件路径的时空定位）

**Feature ID**: 135
**Name**: Path-Time Positioning（文件路径的时空定位）
**Description**: 在整个框架中引入文件路径的时空定位机制：文件路径提供空间定位，Git 版本标识提供时间定位，只有两者结合才能明确指向一个文件或内容。建立单一概念 owner（`shared/definitions/path-time-positioning-definitions.md`）定义术语、组成（空间组件 + 时间组件，可选内容锚点与独立内容标识）、活路径引用 vs 时间冻结引用边界、规范形态与可接受变体/转义/往返、时间与对象类型语义、只读确定性引擎（`parse`/`format`/`resolve`/`check`，封闭结果类别与退出码，离线零写盘、不联网、不 fetch、不改 Git 状态）对非 Git/浅克隆缺对象/脏工作区/重命名不跟随/路径安全的如实失败、框架各面 MUST/MAY/MUST NOT 采用义务与兼容/迁移范围；复用-first，不新增第二套机制/存储/注册表/运行时/调度器/依赖/命令/技能。
**Status**: Planned
**Created**: 2026-12-22
**Last Updated**: 2026-12-22（requirements 落盘：FR-001…FR-023 / SC-001…SC-010 / Shared Strings 6 条 / A-01…A-17 / RS-001…RS-008 / EP-001…EP-006；validator status ok 0 error / 0 warning；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass；E3 not-run-docs-only（stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b）；候选绑定扫描留 clarify 复扫）；clarify 2026-12-22 落账：Mode A 9 条追加裁决（Q-03 保留独立 Feature 135 Draft 不改绑；Q-04 resolved 留 implement glossary `origin=auto`/`status=proposed`；Q-01/Q-02 保持 deferred 归 plan）；新增 `### 采用分类判据与面类映射` 表；FR-005…FR-014、FR-019、FR-021…FR-023 与 SC-002…SC-005、A-03…A-17、Edge Cases 收紧；validate-requirements status ok 0 error / 0 warning（462 行 / 33 definition rows / 6 shared strings）；pre-analyze --stage requirements decision=pass（0 error / 5 advisory 均为计划交付路径）；overlap-check decision=clear；flow-class execution / - / source=declaration；E3 not-run-docs-only（stage_base=b598bbfe57bec6629b0bcb38420e874657713e1d）；`**Input**` 未改动（114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`）；plan 2026-12-22 落账：Status `Draft → Planned`（两载体同趟）；plan 设计 bundle（`plan.md` / `research.md` M-01…M-16 + R-01…R-12 / `data-model.md` 12 实体-17 不变量-28 校验规则 / 4 契约 62 条款 C-01…C-62 / `quickstart.md` S-1…S-9 / `feature-ref.md`）；Q-01 裁定（CLI 旗标/输出 schema/错误模板/事实键名）；Q-02 裁定（最小接线 16 源文件 = 3 shared workflow + 3 command templates + 10 skills；agent 面实测无直接写入者）；Decision Tensions T-001…T-004；Fact Impact Sweep F-1…F-11（affected 4 个既有测试节点，同趟精确重钉且不削弱）；EAS standard 74 成员；pre-analyze `--stage plan` decision=pass（0 error；advisory 为待落地交付路径/示例占位）；validate-decision-tensions ok 0/0（4 records）；clause_extract 4 files `md-bold-closed` C-01…C-62 连续；validate-requirements ok 0/0；sync-mirrors `--check` rc 0 基线；overlap-check decision=overlap（checked=116 / current_paths=21 / overlaps=203，全部按 §7.4 归属裁决记录于 `feature-ref.md` §7 与 `test-evidence/overlap-plan.json`）；flow-class lookup `execution` / `-` / `source=declaration`；E3 `not-run-docs-only`（stage_base=54083aa02ab52807d896f0a255d010633860310d）；同作者审计 A/B 已执行并在 `test-evidence/plan-audit.md` 记录处置；`**Input**` 未改

**Readers**: spec-kit 维护者、框架代理与贡献者、下游项目读者——需要核对 Feature 135（Path-Time Positioning（文件路径的时空定位））的问题范围、需求契约、当前状态与交付面的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 135 的定义、规范形态、解析/校验语义、框架采用义务、阶段状态与证据，或追溯其 requirements 阶段裁决时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `135-path-time-positioning` (2026-12-22, per the dispatch brief's fixed identity 135 / slug `path-time-positioning`; `create-new-requirements.sh` intentionally not run).

Motivation: Spec Kit and its artifacts (`.specify/` runtime, docs, evidence, history, review records) live under Git, yet current positioning is split into spatial-only forms (repo-relative paths, `path:line`, `path#Heading` pinning locators, docs `Source:` pointers, skill reference paths) and temporal-only forms (commit SHAs, `base..head` ranges, `REVIEW_BASE`/`REVIEW_HEAD`, state spine `stage_base_commit`, journal `persistent:commit:<sha>`, seal `pinned_commit`). The commission asks the whole framework to introduce a path + Git-version composite positioning mechanism.

The feature lands one concept owner document (`shared/definitions/path-time-positioning-definitions.md` + runtime mirror), one minimal declaration fact (`shared/declarations/facts/path-time-positioning.yaml`), one read-only deterministic engine (`scripts/python/path-time-positioning.py` + mirror), and minimal pointer-level wiring into existing carriers and authoring/consumption surfaces; it introduces no second storage, registry, runtime, scheduler, dependency, command or skill, and does not rewrite existing records.

## Latest Review

Requirements 阶段（2026-12-22，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字承载派发简报 §1.1 的用户委托原文（114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`；Commission Fidelity XXV；FR-001、SC-010）；逐字符比对记录见 `test-evidence/verbatim-check.txt`。
- **概念与相邻边界（US1）**：定义时空定位 = 空间组件（仓库根相对路径 + 可选内容锚点）+ 时间组件（解析为唯一提交对象的 Git 版本标识），缺一不可；区分活路径引用与时间冻结引用；相邻概念边界表覆盖普通路径/链接、`path#Heading`、`path:line`、技能引用、证据指针、journal 指针、提交/区间引用、依赖版本 pin、seal `pinned_commit`、状态脊时间字段、Anchor/Goal、git 用法与内容标识（FR-002…FR-004、SC-001）。
- **规范形态与转义（US2）**：规范文本形态 `<完整提交对象ID>:<仓库根相对路径>[#<锚点>]`；可接受时间输入变体（完整/缩写提交、tag、branch、`HEAD`）解析归一化；锚点封闭集 `line` / `heading` / `symbol`（`path#Heading` 语义对齐）；路径含 `@`/`#`/`:`/空格/Unicode 有封闭转义与解码后校验；结构化等价形态与往返一致性；既有 `path#Heading` pin-audit 不变（FR-005、FR-006、SC-002）。
- **只读确定性引擎与如实失败（US3）**：动作封闭 `parse`/`format`/`resolve`/`check`；11 类封闭结果与退出码 0/1/2；离线、只读（零写盘、不联网、不 fetch、不改 Git 状态）、双跑输出一致；非 Git/浅克隆缺对象/路径不存在/非普通文件/锚点不可解析/内容不一致/路径越界等如实失败，不伪造成功（FR-007…FR-012、SC-003、SC-004）。
- **时间语义与仓库状态（US4）**：不可变完整提交 vs 可变 ref；annotated tag 剥离；对象类型限定为 commit 与常规文件 blob；区间/相对 revision 表达式拒绝；脏工作区以观察值披露、不等同提交内容；重命名不跟随；大小写/Unicode 精确匹配（FR-010…FR-012、SC-004）。
- **采用义务与兼容（US5）**：活路径引用保持空间-only 不被强制冻结；时间冻结引用须自包含规范定位符或同记录显式时间上下文（`REVIEW_BASE`/`REVIEW_HEAD`、`baseline_commit`、`stage_base_commit`、`pinned_commit` 等）；既有载体/指针文法不变，不回溯重写；作者/消费面指针式接线（FR-013…FR-017、FR-020、SC-005、SC-006）。
- **复用-first 与闭合（US6）**：单一 owner + 最小事实 + 只读引擎 + 最小指针接线；零第二机制/存储/注册表/运行时/依赖/命令/技能；声明事实登记并读取；双身份镜像、framework-map、glossary 提案、守卫与变异演练、委托保真与范围闭合（FR-018…FR-023、SC-007…SC-010）。

门读数：`validate-requirements.py` status ok（0 error / 0 warning；431 行 / 33 definition rows / 6 shared strings；七项检查全 pass）；`flow-class-check.py --action lookup --unit-id "spec:135-path-time-positioning"` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error；missing-path advisory 为 plan/implement 交付路径）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`）。

Clarify 阶段（2026-12-22，Mode A，无人值守自裁决）追加 9 条裁决（`## Clarifications` Session 2026-12-22）：

- **Q-03（resolved）**：按 reuse-first 门复扫保留独立 Feature 135（`Draft` 不迁移、不改绑；128 数据行 / 119 详情文件 / 主题关键词仅自身与两处无关命中 / 保留标识符 0 命中 / 候选无同主题 sibling 先例；读数见 `test-evidence/clarify-binding-rescan.txt`）。
- **Q-04（resolved）**：词汇表词条留 implement 收尾经既有 glossary 协议以 `origin=auto` / `status=proposed` 落盘并指向 owner（unattended 无用户确认，不用 `user`/`confirmed`）；本阶段不写入 `.specify/glossary.md`。**Q-01/Q-02（保持 deferred）**：分别归 `/speckit.plan` 的 CLI/JSON/文案/事实精确键名与 plan Fact Impact Sweep 精确接线集合；其语义边界已由本次 clarify 固定。
- **规范形态与转义（Q/A 3）**：第一个 `:` 切分（路径内 `:`、`@`、空格、Unicode 字面数据）；首个未转义 `#` 分锚点、首个 `=` 分种类/值；封闭转义闭集恰为 `%25`/`%23`（大写），其他 `%XX`/孤立 `%`/未转义 `#` 一律 `invalid-locator`；`parse(format(x)) == x` 的 `x` 限规范结构化位置值（不含内容标识）；`format` 只接受完整小写提交 ID/合法路径/规范锚点并拒绝缩写、可变 ref、大写十六进制；既有 `path#Heading` 语法/行为不变（FR-006、SC-002）。
- **内容锚点语义（Q/A 4）**：`line`（无符号无前导零 1-based 十进制、LF 切行、空 blob 0 行）、`heading`（与 `path#Heading`/`pin-audit.py::_heading_texts` 同源、去首尾空白逐字相等、区分大小写、全 blob 恰命中一次）、`symbol`（ASCII 标识符 `[A-Za-z_][A-Za-z0-9_]*`、整标识符字面匹配、全文含注释/字符串恰一次、不做语言语义解析）；空锚点值 `invalid-locator` vs 非空非法值 `anchor-unresolvable`；二进制 = 严格 UTF-8 解码失败或含 NUL（带锚点 `anchor-unresolvable`）；内容标识独立于文本语法与往返比较，格式非法退出 2、不匹配 `content-mismatch`（FR-005、FR-008、SC-002）。
- **时间与仓库状态（Q/A 5）**：完整提交 ID 40/64 位须匹配仓库对象格式、小写十六进制；完整形状长度不符/缩写歧义/非 commit/annotated tag 剥离后非 commit 判 `revision-unresolvable`；可变 ref 调用时一次解析并归一化，冻结载体只允许完整提交 ID；工作区观察四值 `not-applicable`/`clean`/`dirty`/`absent` 的精确判定条件；解析只针对提交树/blob，不读工作树/索引内容；浅克隆 `object-missing` 不 fetch；显式仓库上下文、禁止引擎自身路径或 `.specify/` 祖先搜索自定位，嵌套 worktree 解析为其自身 gitdir/HEAD/对象库（FR-010…FR-012、SC-004）。
- **采用分类判据（Q/A 6）**：新增 `### 采用分类判据与面类映射` 表（判据问句 + 14 个面类映射）；活路径引用与时间冻结引用边界、混合载体按字段/行归类、多提交记录逐路径绑定、既有指针前缀/文法不变且不造第二套文法（FR-013、FR-014、SC-005）。
- **引擎契约与复用边界（Q/A 7–9）**：`parse`/`format`/`resolve`/`check` 四动作语义闭合；退出码 `2>1>0`、空输入集合退出 2、批量输入序稳定带索引、重复项各自独立；11 类封闭结果与 `format` 拒绝归类；声明事实经 `declaration_reader` 读取失配/损坏退出 2；既有 owner（pinning/pin-audit、evidence、journal、seal、skill-reference、docs pointer、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer/journal）语义与格式不变；新增落点恰为一个 owner 文档、一份最小声明事实、一个只读引擎 + 指针接线 + 守卫/镜像/glossary 义务（FR-007…FR-009、FR-018…FR-022、SC-003、SC-007、SC-009）。

clarify 门读数：`validate-requirements.py` status ok（0 error / 0 warning；462 行 / 33 definition rows / 6 shared strings）；`pre-analyze-check.py --stage requirements` decision=pass（0 error / 5 advisory 均为计划交付路径）；`overlap-check.py` decision=clear；`flow-class-check.py --action lookup` execution / - / source=declaration；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`，stage_base=`b598bbfe57bec6629b0bcb38420e874657713e1d`）；`**Input**` 逐字未改。

Plan 阶段（2026-12-22，无人值守）：

- **设计产物**：`plan.md`（26 条宪法动态表 25 Pass + 1 Partial（XIV，Complexity Tracking + T-002）、4 条 Decision Tensions、EAS 74 成员、Fact Impact Sweep 11 类 pattern/4 affected、Execution Premises EP-001…EP-006、Inherited Blockers 15 抽取行 + 零行读数、SC-001…SC-010 Acceptance Coverage）；`research.md`（M-01…M-16 / R-01…R-12）；`data-model.md`（E-01…E-12 / I-01…I-17 / V-01…V-28）；`contracts/`（4 文件 62 条款 C-01…C-62：positioning-semantics C-01…C-14 / grammar-and-anchors C-15…C-33 / engine-interface C-34…C-48 / declaration-and-wiring C-49…C-62）；`quickstart.md`（S-1…S-9，逐例前提、route (b) 钉住与 teardown）；`feature-ref.md`（21 共享交付根、10 镜像行、FR/SC 映射从条款尾标抽取、overlap 归属裁决）。
- **Q-01 裁定**：引擎 CLI 选项封闭 `--action {parse,format,resolve,check}` / `--locator` / `--structured` / `--repo` / `--format {text,json}` / `-h|--help` / `--version`；JSON/text 输出 schema 与错误消息模板、退出码 0/1/2 及 `2>1>0`、结构化输入例外与校验顺序、声明事实 7 个 statement 键（actions/anchor_kinds/time_input_categories/result_categories/workspace_observations/canonical_form_tokens/exit_codes）均在 `contracts/engine-interface.contract.md` 与 data-model E-08 钉死。
- **Q-02 裁定**：最小接线集合 16 个源文件（3 shared workflow：`evidence-step.md` / `feature-integration.md` / `acceptance-hardening.md`；3 命令模板：`implement.md` Pinning 之后 consumer bullet / `review.md` / `seal.md`；10 技能：review-feature-quality / review-sdd-process / code-review / implement-feature / seal-artifact / collect-evidence / manage-features / manage-history / memory-record / sdd-loop-driver `SKILL.md`）；每个仅增补指向 [[STR-001]] 的指针句，不复制闭集且不冻结活引用；代理模板经实测无直接写入时间冻结内容主张者，不编辑（C-54）；`framework-map.md` +3 行；镜像/副本由既有生成器产出。
- **审计与门**：同作者检测按 `objective-analysis-gate.md` 委派两个 fresh-context 只读子代理（A 宪法/范围；B 生成后质量/一致性），发现全部确认项已在产物中修复并记录于 `test-evidence/plan-audit.md`；确定性门读数落 `test-evidence/plan-gates.txt`。

## Key Changes

1. 概念 owner 文档 `shared/definitions/path-time-positioning-definitions.md`（+ `.specify/shared/` 镜像）：术语与定义、组成、活路径 vs 时间冻结区分、相邻概念边界表、规范形态与可接受变体/转义/往返、时间/锚点/内容标识值域、解析与校验语义（封闭结果与退出码）、框架面采用分类表、兼容与非目标（FR-002…FR-006、FR-013、FR-014）。
2. 最小声明事实 `shared/declarations/facts/path-time-positioning.yaml` + `shared/declarations/contract.yaml` 登记：封闭机器值域（锚点种类、结果类别、时间输入类别、规范形态 token）经 `declaration_reader.py` 读取（FR-019）。
3. 只读确定性引擎 `scripts/python/path-time-positioning.py`（+ `.specify/` 镜像）：`parse`/`format`/`resolve`/`check`；封闭结果类别与退出码 0/1/2；离线、零写盘、不联网、不 fetch、不改 Git 状态；脚本接口契约（FR-007…FR-012）。
4. 既有载体的最小指针式接线（作者/消费面、共享 workflow/guideline、模板/技能/指令面）与 `framework-map.md` 登记、glossary 术语提案（经既有协议）、docs-sync 评估（FR-016、FR-022）。
5. 兼容边界保持：`path#Heading`/pin-audit、证据合同/`evidenceRefs`、journal 指针文法、技能引用、docs `Source:` pointer、`path:line`、seal `pinned_commit`、`base..head`/`REVIEW_*`、`stage_base_commit` 语义与格式不变、不回溯重写（FR-015、FR-017、FR-020）。
6. 确定性守卫与变异演练：文法/转义/往返夹具、引擎结果与退出码、只读/确定性、时间/仓库状态/路径安全、事实登记漂移、接线与镜像一致；经唯一入口 `scripts/bash/run-tests.sh` 运行（FR-021）。
7. 复用-first 与范围闭合：零第二存储/注册表/运行时/依赖/命令/技能；框架源与 `.specify/` 镜像经 `sync-mirrors.py` 零漂移；包含性声明按五要件判定（FR-018、SC-007…SC-010）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/135-path-time-positioning.md
- Requirements: .specify/specs/135-path-time-positioning/requirements.md
- Quality Checklist: .specify/specs/135-path-time-positioning/checklists/requirements.md
- Evidence: .specify/specs/135-path-time-positioning/test-evidence/（flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / measurements-2026-12-22.txt / candidate-binding.txt / requirements.jsonl）；clarify 证据（clarify-binding-rescan.txt / clarify-taxonomy-scan.txt / clarify-gates.txt / clarify.jsonl）；plan 证据（plan-gates.txt / plan-measurements.txt / plan-audit.md / plan.jsonl / fact-impact-sweep.txt / overlap-plan.json / eas-snapshot-<sha>.txt / dirty-file-baseline.txt）
- Plan: .specify/specs/135-path-time-positioning/plan.md / research.md / data-model.md / contracts/（4 文件）/ quickstart.md / feature-ref.md

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-22 | requirements | Draft | FR-001…FR-023 / SC-001…SC-010 / Shared Strings 6 / A-01…A-17 / RS-001…RS-008 / EP-001…EP-006；`validate-requirements.py` status ok（0 error / 0 warning；431 行 / 33 definition rows / 6 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error；missing-path advisory 为 plan/implement 交付路径）；E3 `not-run-docs-only`（stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b）；Feature 135 注册为 Draft（Total Features 127 → 128）；候选绑定留 clarify 复扫（A-03 / Q-03） |
| 2026-12-22 | clarify | Draft | Mode A 9 条追加裁决（Q-03 保留独立 Feature 135 Draft 不改绑；Q-04 resolved；Q-01/Q-02 deferred 归 plan）；新增 `### 采用分类判据与面类映射` 表；规范形态/封闭转义 `%25`/`%23`/锚点判据/时间与工作区观察/引擎动作与退出码/批量与空输入/既有 owner 边界收紧；FR 23 / SC 10 / Assumptions 17 / Shared Strings 6（计数不变）；`validate-requirements.py` status ok（0 error / 0 warning；462 行 / 33 definition rows / 6 shared strings）；`pre-analyze-check --stage requirements` decision=pass（0 error / 5 advisory 均为计划交付路径）；`overlap-check` decision=clear；flow-class lookup `execution` / `-` / `source=declaration`；E3 `not-run-docs-only`（stage_base=b598bbfe57bec6629b0bcb38420e874657713e1d）；`**Input**` 未改 |
| 2026-12-22 | plan | Planned | Draft → Planned（两载体同趟）；plan 设计 bundle = `plan.md` / `research.md`（M-01…M-16 / R-01…R-12）/ `data-model.md`（12 E / 17 I / 28 V）/ 4 契约 62 条款 C-01…C-62 / `quickstart.md`（S-1…S-9）/ `feature-ref.md`；Q-01 裁定（`--action {parse,format,resolve,check}`、`--locator`/`--structured`/`--repo`/`--format text|json`、JSON/text schema、错误模板、7 statement 键）；Q-02 裁定（最小接线 16 源文件 + framework-map 3 行；agent 面实测无直接写入者；镜像/副本生成器）；Decision Tensions T-001…T-004；Fact Impact Sweep F-1…F-11（affected 4 个既有测试节点精确重钉不削弱）；EAS standard 74 成员；26 行宪法检查 25 Pass + 1 Partial（XIV → Complexity Tracking + T-002）；`pre-analyze-check --stage plan` decision=pass（0 error；advisory 为待落地交付路径/示例占位）；`validate-decision-tensions.py` ok 0 error / 0 warning（4 records）；`clause_extract.py` 4 files `md-bold-closed` C-01…C-62 连续；`validate-requirements.py` status ok 0 error / 0 warning（462 行 / 33 definition rows / 6 shared strings）；`sync-mirrors.py --check` rc 0 基线无漂移；`overlap-check.py` decision=overlap（checked=116 / current_paths=21 / overlaps=203，全部按 efficiency-model §7.4 归属裁决记录于 `feature-ref.md` §7 与 `test-evidence/overlap-plan.json`）；flow-class lookup `execution` / `-` / `source=declaration`；E3 `not-run-docs-only`（stage_base=54083aa02ab52807d896f0a255d010633860310d）；同作者只读审计 A/B 已执行并处置（`test-evidence/plan-audit.md`） |
