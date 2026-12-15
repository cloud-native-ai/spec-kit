# Feature Detail: Self-Explanatory Framework Integration（不言自明的框架集成）

**Feature ID**: 082
**Name**: Self-Explanatory Framework Integration（不言自明的框架集成）
**Description**: 把访谈收敛的“不言自明（Self-explanatory）”概念落成框架集成：宪章模板/live 宪章新增原则并指向运行时 owner，instructions 模板/live 文件新增常驻小节，三份 shared owner 文档镜像并随 `specify init` 分发，契约测试与 glossary 条目把集成钉住；客户端指针使用 `.specify/shared/...`，instructions 预算按最小必要幅度上调；`/speckit.improve` 接线登记为 `OI-082-01`，不在本特性。
**Status**: Ready for Review
**Created**: 2026-11-04
**Last Updated**: 2026-11-05

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 082（Self-Explanatory Framework Integration（不言自明的框架集成））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 082（Self-Explanatory Framework Integration（不言自明的框架集成））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

访谈 `/speckit.interview` 已将“不言自明（Self-explanatory）”收敛为三份框架制品：概念定义 `shared/definitions/self-explanatory-definitions.md`、实践指南 `shared/guidelines/self-explanatory.md`、优化工作流 `shared/workflow/best-practice-optimization.md`。本特性只做**框架集成**：让宪章与 instructions 的输出指向这些 owner，让三份文档随镜像与 `specify init` 到达客户项目，并用契约测试把“删掉原则/小节/镜像就会变红”钉住。

关键裁决（详见规格 § Assumptions A1–A11 与 § Clarifications § Session 2026-11-04）：

- **Flow Class = `execution`**（mixed-oracle）：治理文本由读者判，模板生成、镜像一致性与契约测试由机器判；缺陷最先在机器面暴露。
- **绑定新建 Feature 082**：复核 079 双语表述、051 用户可理解性、052 快速失败、029 共享参考目录后均无归属。
- **客户端指针 = 运行时路径** `.specify/shared/definitions/self-explanatory-definitions.md`；框架源 owner 仍是 `shared/...`。模板会被原样复制到客户项目，只有运行时路径可解析。
- **instructions 预算**：live 文件 32,739 B，预算 32,768 B，余量 29 B；新增小节必然超预算，裁决为在新增小节同一变更中按**最小必要幅度**上调 `INSTRUCTIONS_BUDGET_BYTES` 并记录理由。
- **不新建宪章生成器**：宪章由 `manage-constitution` 技能从模板引导；instructions 由 `scripts/bash/generate-instructions.sh` 增量注入。
- **`/speckit.improve` 接线**：登记为 `OI-082-01`，本特性只镜像工作流文档，不接线。

## Latest Review

- **2026-11-04 requirements**: `/speckit.requirements` 落 `requirements.md`（4 用户故事 / 12 FR / 8 SC / 3 Shared Strings）与 `checklists/requirements.md`；`validate-requirements.py` `status: ok`（0 error / 0 warning；171 行 / 20 定义行 / 3 shared strings）；`flow-class-check.py --action lookup` → `execution` / `-` / exit 0；`Related Feature` 当时保持 `Need clarification`。
- **2026-11-04 clarify**: Mode A；同作者扫描按 `objective-analysis-gate` 委托 fresh-context 只读子代理，8 个 material findings——4 个事实性修正（生产者归属、模板变异侧、US1 不假设生成器、SC-002 baseline）直接落盘，4 个用户裁定（Feature 082、预算上调、运行时指针、OI-082-01）写回规格；新增 SC-009 与 STR-004。重构后 `validate-requirements.py` `status: ok`（0 error / 0 warning；181 行 / 21 定义行 / 4 shared strings）；Feature 082 索引行与详情落盘。
- **2026-11-05 tasks**: `/speckit.tasks` 落 `tasks.md` — **53 行**（Setup 3 + Foundational 3 + US1 12 + US2 10 + US3 10 + US4 9 + Polish 6），Tests Mode **ON**（宪章 IV MUST 级「先测后做」叠加 VII 的 template-only 判定，守卫对象是内容/标题集合/字节相等，故无单元/集成测试行）；`[green:]` 认领 **34** 条条款（`account-clause-coverage.py` → `claimed clauses (this feature): 34`，C-1…C-34 各被认领一次；`uncovered beyond baseline: 1` 是 `constitution-double-landing.contract.md#C-20` 的记账孪生——该条款正文只写在 `mirror-distribution.contract.md` 一处，会计按物理定义文件归属，而 T010 经同一条款也解析到的文件认领，非未认领条款；`claimed clauses 34` 已去重双定义）；`validate-tasks.py` **PASS**（0 error / 32 warnings，三类 warning 逐类在文件 § Adjudicated validator warnings 裁毕）；`pre-analyze-check.py --stage tasks` pass（errors=0，fr=12，sc=9，tasks=53）；`coverage-baseline.txt` 于 `f712cf58` 冻结（513 条基线内未覆盖名）；`decomposition-check.py --mode tasks` 经用户裁定把 `TASK_CEILING`/`TASK_MAX` 40 → 60 后 `proceed`。Feature 状态**保持 `Planned`**——`Implemented` 属 `/speckit.implement`。
- **2026-11-05 implement**: `/speckit.implement` 收口 — 53/53 任务行 `[X]`（0 `[ ]` / 0 `[>]` / 0 `[~]`），`## Completion Gate` 四行在终态树上重测：**GATE-1 PASS**（命名三套件 37 passed rc 0；第四守卫类 + 基线邻接集 821 passed / 1 failed，该失败 `test_proactive_trigger_section.py::test_c11_gate_scan_total_unchanged` 在 `baseline-failed.txt` 内，`comm -13` 为空）、**GATE-2 PASS**（六 `ok` 镜像对 + 六 `cmp` IDENTICAL + `regen --check` `OK:`）、**GATE-3 PASS**（`grep -cE '^- \[[ >~]\]'` → 0）、**GATE-4 PASS**（`final` 路径 SC-001/003/004/005 全 `pass` 且 smoke 三字段齐备）；`verification.md` 记录 SC-001…SC-009 九条状态行（SC-006 为 `supporting` 且**如实**记 `partial`：M-1…M-5 五条变异腿有捕获红、M-6 在套件内自检、真实树同组绿通过排除 EP-003 既有红得到；五字段 measurement ladder 齐全），十条 evidence record 全部通过模板派生的绑定检查（9 green / 0 red / 0 unverified）；smoke = 四个守卫模块同跑，两次运行各 42 passed rc 0；closure verdict **`accept`**（`final_path` pass 4 / total 4 / unknown 0；四条件全 True；`RS-004_joint_acceptance=pass`）；`DoD Status` `pending → done`（七行全数满足，无 void 行）；`PLAN-EDIT: none`；未进入 review、未合并、未 push。
- **2026-11-05 review**: `/speckit.review` 续段（代码段已先行：`code-review.md`，base `2f6b8bbb` → head `b2880fa0`，`renderer: text`）。四段全跑：**代码段** `pass`（`git-delta-review.sh report --summary --file code-review.md` → `blocking_entries=0`、`gate=allow`；本段补写了模板强制要求的覆盖率回执块 `changed 69 / judged 69 / skipped 0 / gap 0`）；**过程段** 0 P0 / 3 P1 / 3 P2；**产物段** `pass`（覆盖 `7 / 7`，missing none，零产物 finding）；**实现段** `pass`（smoke 三字段齐备并本段重跑 `42 passed rc 0`；scope pass，regression 在本段修复后 pass）；**ARC** 复制 `final_path` = pass 4 / blocked 0 / deferred 0 / partial 0 / fail 0 / unknown 0 / total 4，verdict `accept`，与声称状态 `agree`。逐条应答代码段意见：①**IMPORTANT a7 计数 pin** — 不同意其前提（实测 base `2f6b8bbb` 上 pin 31/32、产物 31/32 → a7 在 base **是绿的**；`baseline-failed.txt` 与基线全量日志均**不含** a7，`878c03ab` 的 30/31 红已由 Feature 078 的 closure-repair `4e23dad2` 修复，早于本特性 base），但**同意其结果**：本特性把模板/live 的 `##` 计数推到 32/33 而 pin 未动，head 上 a7 **红**（`assert 32 == 31`）——**已修复**（pin 改 32/33、加 live−tpl 偏移断言；变异删除一行 `##` 即转红，模板随后按 sha256 `44ea5381d660…` 复原并核验）；②**IMPORTANT M-1..M-6 复用** — 同意，**已修复**：part-8 五条腿改号 `G-1..G-5` 并加归属表（逐条映射到所证明的契约条款与不得混淆的契约腿），runner 逐字转写保留原 token（git-ignored scratch，重跑即替换已捕获证据）；`C-21` 归属写清为 **part-4 构建红 / 属 C-14**，而把它写进 instructions 契约变异表属 **plan-owned**，记录为 finding F-3 未改契约；③**QUESTION delta hygiene** — 已答：状态翻转入 `1f6ab51c`（7 文件），spine 的 part-10b 写入在 `b2880fa0`（9 行），故表不能单独回答；但每个 `test-evidence/implement-part-*.md` 都声明 `stage_base`，per-part 时间线仍可从产物恢复，无需代码修复（残留为 F-4）；④**SUGGESTION 三个硬编码计数** — 同意，**已修复**：`test_x13` 三值改为从产物派生（并加非零反空断言），变异 pin 17 → 红，随后复原。修复范围仅非 plan-owned / 非 requirements 文件（`PLAN-EDIT: none`）。定向测试：三模块 128 passed / 1 failed（该失败 `test_g9_total_equals_frozen_baseline` 在 `baseline-failed.txt` 内，属 EP-003 继承红）；四个守卫类 + 预算载体 55 passed；smoke 42 passed rc 0（证据 `test-evidence/review-stage-checks.md`）。状态门四条件全满足（无 `[~]`、review 证据齐备、`code-review.md` 无 `blocking`、无 final-path SC 落在 blocked/deferred/fail）→ **`Implemented` → `Ready for Review`**。未合并、未 push。

## Latest tasks-stage entry (2026-11-05)

`/speckit.tasks` landed the dependency-ordered breakdown; the Feature stays **Planned** (`Implemented`
belongs to `/speckit.implement`):

- `tasks.md` — 53 rows: Setup 3 + Foundational 3 + US1 12 + US2 10 + US3 10 + US4 9 + Polish 6.
- Tests Mode **ON** (Constitution IV, MUST-level "tests before new behavior") overlaid with the
  template-only gate (Constitution VII: no runtime code, so the guards are structural contract tests
  on content/heading-sets/byte identity).
- `[green:]` claims: `account-clause-coverage.py` reports `claimed clauses (this feature): 34` with
  `uncovered beyond baseline: 1`. The single beyond-baseline name is
  `constitution-double-landing.contract.md#C-20`, although T010 claims it: the accountant attributes
  a clause to the contract file that physically **defines** it (C-20's body is written once, in
  `mirror-distribution.contract.md`, and the other two files carry a pointer — C-20 is therefore
  defined twice in the corpus and deduped), while the claim names the file through which the same
  clause also resolves. `claimed clauses 34` already de-duplicates the double definition, so this
  line is a bookkeeping twin, not an unclaimed clause; recorded here rather than repaired, because
  re-cutting the claim would break the clause→row mapping T010 documents.
- `validate-tasks.py` **PASS** (0 error / 32 warnings, every warning class adjudicated in the file's
  § Adjudicated validator warnings); `pre-analyze-check.py --stage tasks` **pass** (errors=0,
  advisories=0, fr=12, sc=9, tasks=53); `doc-consistency-check.py --faces evidence` pass;
  `coverage-baseline.txt` frozen at `f712cf58` (513 pre-existing uncovered names in the corpus).
- Premise re-measurement recorded in `test-evidence/tasks-stage-premises.md`: budget 32768 / live
  32739 B, gate total 27, mirror `--check` exit 0 with `shared/` at 65 files, template/live roster
  17/18.

## Latest plan-stage entry (2026-11-05)

`/speckit.plan` landed the design artifact set and advanced `Draft → Planned`:

- `plan.md` — summary, technical context (no new runtime dependency), an 18-row Constitution Check derived from the live roster (no Fail, no Partial), 2 decision tensions (`T-001` budget raise vs. compression-first, `T-002` one literal on two surfaces), 10-row mirror obligation table stated against the measured baseline, 4 execution premises (`EP-003` falsified → `fallback`: the gate-scanner total is 27 while two tests pin 23, pre-existing and out of scope), `Inherited Blockers: Dependency set: none`.
- `research.md` — measured baseline `B-1…B-7` (both mirror readings kept), 7 resolved unknowns (`R-1` budget arithmetic and the record its commit must carry, `R-2` gate-scan neutrality, `R-3` numeral-agnostic matching, `R-4` reuse map, `R-5` distribution reads sources not mirrors, `R-6` projected-surface wording, `R-7` glossary mechanism), and a 7-row re-measure list for the next stages.
- `data-model.md` — `E-1…E-8` entities, `V-1…V-19` validation rules, `T-A`/`T-B` state transitions.
- `contracts/` — 34 clause ids `C-1…C-34` across 4 files, plus 6 mutation legs `M-1…M-6`.
- `quickstart.md` — `S-0…S-7`; 5 executed with output pasted, 3 pinned per-example with their premises.
- `feature-ref.md` — 14-row delivery surface, 3 suites reused without modification, 7 disclosed rulings.
- `test-evidence/plan-stage-checks.md` — baseline measurements and the E-3 `stage-status` row (`status=not-run-docs-only`).

## Key Changes

1. 宪章模板新增“Self-Explanatory Structure (不言自明)”原则，`manage-constitution` 必含清单加入该标题，live 宪章同步并推进版本。
2. instructions 模板新增常驻小节，指向客户端可解析的运行时 owner 路径；live 文件由生成器增量注入，兼容符号链接保持不变。
3. 三份 shared owner 文档镜像到 `.specify/shared/`，随 `specify init` 分发。
4. 契约测试覆盖 double-landing、instructions propagation、mirror parity 与 glossary；删除原则/小节/镜像或让其漂移必须变红。
5. instructions 预算按最小必要幅度上调并记录理由；glossary 登记 `不言自明 (Self-explanatory)`，旧名仅作退役变体。

## Implementation Notes

- **Two Hats**：`templates/`、`skills/`、`shared/` 是框架源；`.specify/memory/constitution.md` 与 `.specify/instructions.md` 是本仓运行时输出；`.specify/shared/` 是镜像。MUST NOT 用手改镜像代替源修复。
- **One Source of Truth**：概念 owner 是 `shared/definitions/self-explanatory-definitions.md`；宪章与 instructions 只持有摘要 + 指针，不复制完整定义。
- **测试变异腿**：删除**模板侧**小节后必须直接断言模板/生成器输入缺失；只看 live 文件会让变异空转，因为 live 可能保留旧小节。
- **链接检查**：复用既有 pytest/镜像/链接检查面，不新建独立链接检查引擎。
- **Glossary**：条目按 `origin=auto`、`status=proposed` 登记；旧名“望文生义”只作变体。
- **Out of scope**：`/speckit.improve` 接线（`OI-082-01`）。

## Related Specifications/Requirements

- Specification: `.specify/specs/082-self-explanatory-integration/requirements.md`
  Quality Checklist: `.specify/specs/082-self-explanatory-integration/checklists/requirements.md`
- Concept owner: `shared/definitions/self-explanatory-definitions.md`
- Practice owner: `shared/guidelines/self-explanatory.md`
- Workflow owner: `shared/workflow/best-practice-optimization.md`
- Follow-up: `OI-082-01` in `.specify/memory/register.md`

## Status Tracking

- **Draft**: `requirements.md` + `checklists/requirements.md` exist; Feature 082 bound.
- **Planned**: `plan.md`, `data-model.md`, `contracts/`, `quickstart.md` exist; Constitution Check has no unjustified Fail.
- **Implemented**: tasks closed, every SC has a status row, every `final`-path SC is `pass`, smoke record is `pass`.
- **Blocked**: tasks closed but at least one `final`-path SC is not `pass`.
- **Ready for Review**: review evidence exists; code-segment record has no `blocking`; no `final`-path SC in `blocked`/`deferred`/`fail` without a user waiver. (current)
- **Completed**: human/governance acceptance.

The canonical transition table is owned by `.specify/templates/feature-details-template.md` § Canonical Status State Machine; this section carries no second definition.
