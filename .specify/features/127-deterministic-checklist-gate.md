# Feature Detail: Deterministic Checklist Gate（确定性 checklist 校验门）

**Feature ID**: 127
**Name**: Deterministic Checklist Gate（确定性 checklist 校验门）
**Description**: 为 checklist 阶段补齐确定性校验门与机械 lint：在 `scripts/python/` 新增只读确定性 checklist 校验器（CHK 编号连续性、可追溯、禁起首、`file:line` 解析）与三条机械 lint（FR/SC scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用）；修正 checklist 模板缺 Readers/Reading scenario（G-checklist-reader 首跑必败）与 soft cap 40 和 FR/delivery/task 规模区间的冲突；接入 create-checklist 工作流并对 checklist 阶段确定性算子与 `pre-analyze --stage` 划界；相邻修复 create-checklist Wrap-up 缺 `--feature` 与 sanitize unknown-residue 修复入口指向 `/speckit.sanitize --lane layout`；按双身份镜像/副本/编译面机制同步并配定向守卫。
**Status**: Planned
**Created**: 2026-12-16
**Last Updated**: 2026-12-16（requirements 落盘：28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；clarify 回写 FR-003/004/006/007/008/010/011/012/013/014/015/016/017/018/019/020/021/022/023/024/025 + Edge Cases + Assumptions + 新增 STR-006（5 → 6）+ Clarifications 会话（Q 6 → 11）；绑定复扫保留 127；plan 落盘：设计产物 bundle（plan/research/data-model/quickstart/contracts 5 份 42 条款/feature-ref）、Fact Impact Sweep affected 7 test files / 7 fact entries、Constitution Check 26 行全 Pass、门读数与 E3 not-run-docs-only；状态 Draft → Planned；tasks 落盘：tasks.md（T001–T048，10 相位，Tests Mode ON，42 条款 `[green:]` 认领 42/42，28 FR / 9 SC 全覆盖）、coverage-baseline.txt 冻结、门读数（validate-tasks 0 error / 0 warning；decomposition-check --mode tasks proceed 48 task rows ≤ 160；pre-analyze --stage tasks pass 0 error / 69 expected missing-path advisory；account-clause-coverage claimed clauses 42 / beyond baseline 0 / FR 28/28）；E3 not-run-docs-only（stage_base=a0f2403d5）；状态保持 Planned）

**Readers**: spec-kit 框架维护者、参与 SDD 工作流的代理与下游项目的 checklist 使用者——需要核对 Feature 127（Deterministic Checklist Gate（确定性 checklist 校验门））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。
**Reading scenario**: 当需要核对 Feature 127（Deterministic Checklist Gate（确定性 checklist 校验门））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `127-deterministic-checklist-gate` (2026-12-16, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `deterministic-checklist-gate` with ID 127). Motivation: 2026-12-16 feedback 消化的四条 backlog（行 377 / 381 / 389 / 372）指出 checklist 阶段缺确定性校验器、模板缺读者声明导致 `G-checklist-reader` 首跑必败、soft cap 40 与 FR/delivery/task 规模区间冲突、缺三条机械 lint（scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用），以及两处相邻点（create-checklist Wrap-up 缺 `--feature`；sanitize migrate unknown-residue 修复入口未指 `/speckit.sanitize --lane layout`）。

The feature establishes: a read-only deterministic checklist validator engine in `scripts/python/` (candidate `scripts/python/validate-checklist.py`, sibling of `validate-requirements.py` / `validate-tasks.py`) covering CHK numbering continuity, traceability, forbidden leading forms and `file:line` resolution; sibling mechanical lint for the three named families; template/methodology convergence (Readers/Reading scenario lines; soft cap 40 vs delivery/task ranges in one owner); workflow wiring into `create-checklist` with an explicit checklist-stage operator boundary (default: pre-analyze `--stage` roster unchanged); mechanism-side fixes for `--feature` in compiled Wrap-up lines and the sanitize unknown-residue repair entry; and framework-source-first mirror/distribution with targeted guards.

## Latest Review

Requirements 阶段（2026-12-16，无人值守自行裁决并记录）：

- **委托原文逐字承载**：`**Input**` 五段引文（§1.1 授权行 + §1.2 四条 backlog 原文块）逐字保留原语言与标点，回译比对记录于 `test-evidence/verbatim-check.txt`（FR-001、SC-008）。
- **校验器契约**：`scripts/python/validate-checklist.py`（候选路径）只读确定性引擎；接口含位置参数、`--requirements`、`--repo`、`--json`、`-h/--help`、`--version` 与未知选项拒绝；退出码 0/1/2；四类检查 `chk-contiguous` / `traceability` / `forbidden-leading` / `file:line`（FR-003…FR-009）。
- **机械 lint**：三条 lint（`scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference`）落 `scripts/python/` 同族引擎/模块，规则与闭合词汇由 checklist-methodology 单一定义点拥有（FR-010…FR-014）。
- **模板与方法指引缺口**：模板补 `**Readers**:` / `**Reading scenario**:`（前 40 非空行、非空值、可过 G-checklist-reader 首跑）；soft cap 40 与 FR/delivery/task 区间冲突在唯一 owner 收敛为可判定规则；模板不含 spec 本地占位（FR-015…FR-017、A-05、A-06）。
- **工作流接线与划界**：create-checklist 生成后调用校验器并处置 verdict；checklist 阶段确定性算子默认**划界**（`pre-analyze --stage` 保持 requirements/plan/tasks，读数由校验器提供；如需纳入须记录决策与证据）；create-checklist Wrap-up 在机制侧补 `--feature` 并重编译（FR-018…FR-020、A-04、A-07）。
- **相邻修复**：sanitize-materials 的 layout/migration 指引点名 `/speckit.sanitize --lane layout` 为 `unknown-residue` 修复入口（FR-021）。
- **双身份与守卫**：框架源先行、镜像/命令副本/编译面按既有机制同步、fresh init 分发验证、定向守卫测试与既有钉值同趟更新（FR-022…FR-025）。

门读数：`validate-requirements` status ok（0 error / 0 warning；391 行 / 37 definition rows / 5 shared strings）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 0 advisory）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`）。

Clarify 阶段（2026-12-16，Mode A 无人值守自裁，无提问）：

- **校验器与 lint 载体/接口**：单一引擎 `scripts/python/validate-checklist.py` 同时承载四项结构检查与 `--lint <rule>`（或 `all`） 三条 lint；接口 = 位置 `<checklist.md>` + `--requirements`/`--repo`/`--json` + `script_interface_cli.py` 的 `-h/--help`/`--version`/未知选项拒绝（退出 2）；退出码 0/1/2；`--json` 顶层键 `file`/`status`(`ok`/`error`/`degraded`)/`checks`/`errors`/`warnings`/`findings`/`scanned`；闭合词汇与阈值（`FORBIDDEN_LEADING`/`TRACE_MARKERS`/`MODAL_VERBS`+档位/`CREDENTIAL_TERMS`/`CHANNEL_TERMS`/`TRACEABILITY_FLOOR_PERCENT=80`/`SOFT_CAP_ITEMS=40`）= 引擎模块级常量唯一定义点，`shared/guidelines/checklist-methodology.md` 按路径+常量名指针引用并承载规则叙述、溢出声明语法 `**Overflow**:`（`STR-006`）与红/绿示例（FR-004/010/014）。
- **三条 lint 规则细则**：`scope-predicate-drift` 三维（quantifier/condition/subject）归一化键与双端同维比对（被引用 FR/SC ↔ checklist 项、配对 FR ↔ 承载 SC）；`modal-verb-consistency` 闭合七形三档（强 `MUST`/`MUST NOT`/`SHALL`/`SHALL NOT`、中 `SHOULD`/`SHOULD NOT`、弱 `MAY`）缺失/变体/档位冲突；`credential-channel-cross-reference` 触发集（credential(s)/凭据、channel(s)/通道）+ 锚可解析 + 互补触发行双向回引 + 冲突判定（FR-011/012/013）。
- **读者声明与阶段边界**：模板读者行按 `doc-consistency-check.py` `READER_MARKERS` 精确语法（半角/全角冒号、值 strip 非空、前 40 非空行、围栏代码块外），模板派生最小 checklist 经 `--faces reader --path <checklist>` 首跑 exit 0（删行/清值变异报 `reader-declaration-missing`）；边界**划界**——`pre-analyze-check.py --stage` 保持 requirements/plan/tasks 三值不变，`create-checklist` 调用校验器并把 `--json` 落 `test-evidence/checklist-validator-<stem>.json`，driver checklist 阶段 U4 复跑同一命令读取 verdict，driver `stage-prompts.md` § Deterministic Gates 增一行 checklist U4 指针（FR-015/018/019）。
- **Wrap-up `--feature` 与 sanitize/migrate 入口**：生成源修复——`run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（`probe-utils.py` 零改动渲染 `--feature <FEATURE>` 占位），按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 整体传播；`sanitize-materials` layout 指引、`src/specify_cli/__init__.py` 两处 `unknown-residue` 拒绝理由与 `docs/reference/commands/migrate.md` 对应行同指 `/speckit.sanitize --lane layout`（纯文本对齐，语义与既有断言不变）（FR-020/021，A-08 关闭）。
- **同步范围、守卫落点与 Feature 绑定**：compile → regen（4 个已有工具目录副本全量再生）→ sync（`scripts` strict 镜像对）；守卫落点 = 引擎测试（`tests/unit/test_validate_checklist.py` 或 `tests/contract/test_checklist_validator.py`，plan 定名）+ `tests/contract/test_checklist_gate.py`；受钉既有测试（编译传播链、`MAX_SECTION_BYTES=2500`（实测最大 2389 B）、create-checklist §5 recheck 形态、store-layout migration 断言）同趟更新不削弱；Feature 绑定 reuse-first 复扫（003/010/119/114/115 及关键词命中）**保留绑定 127、不改绑**（FR-022…FR-025，A-09/A-12 关闭）。

Clarify 门读数：`validate-requirements` status ok（402 行 / 37 definition rows / 6 shared strings，doc-order pass，0 error / 0 warning）；`pre-analyze-check --stage requirements` decision=pass（0 error / 0 advisory）；`overlap-check` decision=clear；Clarifications Q 行 6 → 11（append-only）；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`，stage_base=518ed1349）。

## Planned Delivery

- **Expected artifact set**: `.specify/specs/127-deterministic-checklist-gate/plan.md` § `### Expected Artifact Set` — form `standard`（含 87 编译单元 / 108 per-tool 副本 / 60 技能镜像的机械枚举与证据落点类声明）
- **Fact impact sweep**: `.specify/specs/127-deterministic-checklist-gate/plan.md` § `## Fact Impact Sweep` — `affected: 7 test files / 7 fact entries`
- **Design bundle**: `plan.md`、`research.md`（Q1–Q8 + M-01…M-19 + C-D1…C-D6）、`data-model.md`（E-1…E-15 / I-01…I-12 / V-01…V-15）、`contracts/`（5 份 42 条款 C-01…C-42）、`quickstart.md`（S-1…S-4）、`feature-ref.md`

## Key Changes

1. Requirements artifact landed: `.specify/specs/127-deterministic-checklist-gate/requirements.md` — 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs; Flow Class `execution`; commission originals preserved verbatim in `**Input**`.
2. Deterministic checklist validator direction: read-only `scripts/python/` engine, house interface contract (`-h/--help`/`--version`/unknown option/exit 0/1/2/`--json`), four check labels with red/green fixtures and tests (FR-003…FR-009).
3. Mechanical lint direction: scope-predicate-drift, modal-verb-consistency, credential-channel-cross-reference with closed vocabularies and red/green fixtures owned by checklist-methodology (FR-010…FR-014).
4. Template & methodology gaps: Readers/Reading scenario lines pass `G-checklist-reader` first run; soft cap 40 vs FR/delivery/task ranges converged in one owner; template stays neutral (FR-015…FR-017).
5. Workflow wiring & boundary: create-checklist invokes validator and records verdict; checklist-stage deterministic operator boundary recorded (default: `pre-analyze --stage` unchanged); create-checklist Wrap-up gains `--feature` via manifest/recompile (FR-018…FR-020).
6. Adjacent fixes: sanitize-materials names `/speckit.sanitize --lane layout` as the `unknown-residue` repair entry (FR-021).
7. Dual identity & distribution: framework-source-first, mirror/copy/compile sync, fresh init fixture distribution, targeted guards without weakening existing pins (FR-022…FR-025).
8. Tasks breakdown landed: `.specify/specs/127-deterministic-checklist-gate/tasks.md` — 48 task rows across 10 phases (Setup, Foundational, US2–US7 + US1 closure, Polish), Tests Mode ON, 42 contract clauses claimed once each via `[green:]`, 28 FR / 9 SC covered, red-first gate and Completion Gate GATE-1…GATE-5 emitted; coverage baseline frozen in `coverage-baseline.txt`.

## Implementation Notes

- 本阶段为 requirements 阶段：只落规格、检查清单、特性注册与 dated 证据；未改任何框架源/镜像或测试。
- 固定身份 127 / `deterministic-checklist-gate` 沿用派发简报 §0；未运行 `create-new-requirements.sh`（spec 目录由驱动 scaffold，就地填写）。
- requirements 阶段默认裁决（A-01…A-15）待 clarify 复扫与 plan 细化；`pre-analyze --stage` 划界与 soft cap 规则方向可在 clarify/plan 依实证修订并留证。
- 测试预算：文档型阶段，E3 stage-status 记 `not-run-docs-only`（stage_base=`3152eaa216f281b881e5df14ca68180fac3e142c`）。
- **plan 阶段新增裁决与落点**：单一引擎 `scripts/python/validate-checklist.py`（[[STR-001]]）的四检查/三 lint 契约、JSON schema、退出码与零写盘（C-01…C-23）；`--lint` 为 lint-only、不带时仅四项结构检查（PA2）；闭合常量单一拥有（PA3）；requirements 缺失一律退出 2、仅 repo 根不可解析降级（PA4）；soft-cap 溢出告警形态（PA5）；模板读者两行（C-24/C-25）与 soft-cap 收敛 + 规则/红绿示例（C-26/C-27）；create-checklist 接线与阈值指针化（C-28/C-29）；阶段划界 + driver 一行指针（C-30）；Wrap-up `--feature` 生成源修复经 compile→regen→sync 全量扇出传播（C-33/C-34，87+108+60 派生文件）；sanitize 技能 + `src` 两处 refusal + `docs` migrate 行同指 `/speckit.sanitize --lane layout`（C-35/C-36）；三个新测试模块 + 既有受钉测试同趟更新不削弱（C-37/C-38）；SC-009 包含性五要件与证据落点类（C-39）。本阶段只落设计制品与证据，实现面留给 implement。
- **plan 门读数**：`validate-requirements` status ok（402 行 / 37 definition rows / 6 shared strings，0 error / 0 warning）；`pre-analyze-check --stage plan` decision=pass；`validate-decision-tensions` 0 error / 0 warning（3 记录）；`overlap-check` 裁决记录于 `test-evidence/plan-gates.txt`；同作者审计落 `test-evidence/plan-audit.md`；E3 `not-run-docs-only`（`test-evidence/plan.jsonl`，stage_base=ab0cf3a9e）。
- **tasks 阶段落盘**：`tasks.md`（T001–T048，10 相位；Tests Mode ON；`[green:]` 42 条款各认领一次、同契约内条款序随行序递增；Plan-Derived Coverage 覆盖 7 affected 条目 + 292 EAS 成员含 4 个机械扇出闭包组行 + 证据落点类）；`coverage-baseline.txt` 冻结（787 行：2 头 + 785 名）与 `test-evidence/coverage-accounting.txt`（claimed 42 / beyond baseline 0 / FR 28/28 / status ok）；`test-evidence/{tasks-gates.txt, tasks-premises-2026-12-16.txt, tasks.jsonl}`；门读数 = validate-tasks PASS 0/0；decomposition-check --mode tasks proceed（fr_count=28, task_count=48）；pre-analyze-check --stage tasks decision=pass（0 error / 69 预期 missing-path advisory）；account-clause-coverage status ok；requirements.md/plan 设计产物未改（零 PLAN-EDIT）。

## Future Evolution Suggestions

- 若后续 checklist 阶段需要更强门禁，可在 clarify/plan 依实证评估把 checklist 纳入 `pre-analyze-check.py --stage` 或表达式算子表，并同步声明层与受钉测试。
- 若 lint 词表在多个项目出现误报模式，可经 feedback 机制积累样本后在方法指引 owner 修订闭合词汇，而非在引擎内加项目特例。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/127-deterministic-checklist-gate.md
- Requirements: .specify/specs/127-deterministic-checklist-gate/requirements.md
- Quality Checklist: .specify/specs/127-deterministic-checklist-gate/checklists/requirements.md
- Evidence: .specify/specs/127-deterministic-checklist-gate/test-evidence/（measurements-2026-12-16.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / requirements.jsonl / clarify-facts.txt / clarify-gates.txt / clarify.jsonl）
- Candidate framework sources (to touch in implementation): `scripts/python/validate-checklist.py`（新引擎 = 结构校验 + `--lint` 三条 lint + 单一定义点常量，+ 镜像）、`templates/checklist-template.md`（`**Readers**:`/`**Reading scenario**:` 行，+ 镜像）、`shared/guidelines/checklist-methodology.md`（soft cap 收敛 + 规则/示例/指针，+ 镜像）、`skills/internal/create-checklist/SKILL.md`（调用校验器 + 指针化阈值 + description，+ 镜像）、`skills/internal/sanitize-materials/SKILL.md`（layout 指引点名 `/speckit.sanitize --lane layout`，+ 镜像）、`templates/commands/checklist.md`（阈值指针化 + per-tool 副本再生）、`scripts/python/run-determination.py`（`ARG_MANIFEST["determine"]["source"]` 增 `--feature`）与 `probe-utils.py --action compile-embeds` 重编译面、`skills/external/sdd-loop-driver/references/stage-prompts.md`（§ Deterministic Gates checklist U4 一行指针）、`src/specify_cli/__init__.py` 两处 `unknown-residue` 报文文本对齐与 `docs/reference/commands/migrate.md` 对应行、定向测试守卫（`tests/contract/test_checklist_gate.py` 等）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-16 | requirements | Draft | 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；validator `status ok` 0 error / 0 warning（391 行 / 37 definition rows / 5 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 0 advisory）；E3 `not-run-docs-only`（stage_base=3152eaa216f281b881e5df14ca68180fac3e142c）；Feature 127 行 + 本详情文件已注册；绑定待 clarify 复扫（A-12） |
| 2026-12-16 | clarify | Draft | Mode A 无人值守自裁 5 条 Clarifications 行（Q 6 → 11，append-only）：校验器/lint 载体与接口/schema/闭合常量 owner；三条 lint 规则细则；读者声明语法与阶段划界（pre-analyze 不变 + driver U4 复跑读数）；Wrap-up `--feature` 生成源修复 + sanitize/migrate 同指 `/speckit.sanitize --lane layout`；同步范围/守卫落点/受钉测试边界 + Feature 绑定复扫保留 127；回写 FR-003/004/006/007/008/010/011/012/013/014/015/016/017/018/019/020/021/022/023/024/025 + Edge Cases + A-02…A-10/A-12/A-15 + 新增 STR-006（5 → 6）；validator `status ok`（402 行 / 37 definition rows / 6 shared strings，doc-order pass）；pre-analyze `--stage requirements` pass（0 error / 0 advisory）；overlap `clear`；E3 `not-run-docs-only`（stage_base=518ed1349，`test-evidence/clarify.jsonl`） |
| 2026-12-16 | plan | Planned | plan 设计产物 bundle 落盘（plan/research/data-model/quickstart/5 contracts 42 条款/feature-ref）；Fact Impact Sweep affected 7 test files / 7 fact entries；Expected Artifact Set standard（含 87 编译单元 + 108 副本 + 60 技能镜像机械枚举）；Constitution Check 26/26 Pass；Decision Tensions T-001…T-003；pre-analyze `--stage plan` pass；validate-decision-tensions ok（3 记录）；E3 `not-run-docs-only`（stage_base=ab0cf3a9e，`test-evidence/plan.jsonl`）；状态 Draft → Planned |
| 2026-12-16 | tasks | Planned | tasks.md 落盘（T001–T048 / 10 相位；Tests Mode ON；42 条款 `[green:]` 42/42 认领；28 FR / 9 SC 任务行全覆盖；red-first T006 + GATE-5）；`coverage-baseline.txt` 冻结（787 行）与 `coverage-accounting.txt`（claimed 42 / beyond baseline 0 / FR 28/28）；门读数 validate-tasks 0/0、decomposition-check proceed（28 FR / 48 task rows）、pre-analyze `--stage tasks` pass（0 error / 69 expected advisory）、validate-requirements 0/0；E3 `not-run-docs-only`（stage_base=a0f2403d5，`test-evidence/tasks.jsonl`）；状态保持 Planned |
