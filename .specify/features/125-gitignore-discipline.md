# Feature Detail: Gitignore Discipline（忽略纪律）

**Feature ID**: 125
**Name**: Gitignore Discipline（忽略纪律）
**Description**: 在 constitution 与 instructions 中增加一个完整流程，让 Spec Kit 框架充分尊重项目 `.gitignore` 及其 pattern：项目 ignore 规则是版本控制排除的权威载体；除封闭例外外，agent 不得创建、遗留、暂存或提交未被 `.gitignore` 覆盖且非意图交付物的文件；流程覆盖创建前分类 → 落盘前忽略校验 → 暂存/提交前门控 → 清理与例外；规则正文落唯一 owner 页，宪法与 instructions 只承载原则/流程摘要与指针；以确定性守卫使约束可判定，并经框架源模板/镜像/init 分发给下游；不改既有 owner 正文、不新增服务。
**Status**: Ready for Review
**Created**: 2026-12-14
**Last Updated**: 2026-12-14（requirements 落盘 → clarify 回写 → plan 落盘：plan 设计产物 bundle、Fact Impact Sweep affected 4 files / 6 entries、Constitution Check 25 行、门读数与 E3 not-run-docs-only → tasks 落盘：tasks.md（30 任务行 / 9 相位；Tests Mode ON；绿点 24/24）、coverage-baseline 冻结 787 行 / 785 名、三门与覆盖读数、E3 not-run-docs-only → implement 落盘：owner 页 + 门控脚本 + 守卫 26/26 绿、宪法/instructions 双落地、镜像生成与分发验证、4 受钉文件重钉、SC 行与 smoke 记录、Completion Gate 读数；状态 Planned → Implemented；review round 2（2026-12-15）：F1/F2/F3 关闭复验、241 定向集 comm -13=0、code-review round 2 gate allow、ARC accept final 3/3、状态 Implemented → Ready for Review）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 125（Gitignore Discipline（忽略纪律））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 125（Gitignore Discipline（忽略纪律））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `125-gitignore-discipline` (2026-12-14, per the dispatch brief's fixed identity). Motivation: agents generate temporary files not covered by the project `.gitignore`, and those files get committed to git accidentally. The user commissioned a complete flow in constitution and instructions so the framework fully respects the project's `.gitignore` and its patterns, eliminating the failure at the rule level.

The feature establishes the principle (project ignore rules are the authoritative carrier of the project's will about version-control exclusion; framework and agents must respect them), the complete instructions flow (before creating → before writing → before staging/commit → cleanup and exceptions), a single owner page for the rule body (OSOT; constitution/instructions hold principle/summary plus pointers only), deterministic guard direction (candidate-path three-state judgment with `git check-ignore` as the single oracle and red/green counterexamples), a closed exception set, and framework-source distribution (template/mirror/init/instructions refresh) under the self-hosting two-hats discipline.

## Latest Review

Requirements 阶段（2026-12-14，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字保留派发简报 §1 原文（含 `@.gitignore` 原样），Commission Fidelity 遵守（FR-001）。
- **宪法形态（默认）**：新增一条独立原则（与 XVII Directory Governance 并列互补），只承载原则 + 指针；双落地契约与守卫计数同趟更新（FR-002…FR-004、FR-020、A-03）。
- **完整流程四阶段**：创建前分类 → 落盘前忽略校验（`git check-ignore` 单一 oracle）→ 暂存/提交前门控（三态判定 + `git add -f` 例外）→ 清理与例外（FR-005…FR-009、A-04）。
- **OSOT owner 落点（默认）**：新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）；既有 owner 页保留 scope 并指针互引；定义点计数 = 1（FR-010、FR-011、A-02）。
- **机械守卫**：候选路径三态判定 + 红/绿反例；判决由程序给出，经唯一入口 `scripts/bash/run-tests.sh` 运行（FR-013、FR-014、A-05）。
- **例外封闭集**：原子写临时文件 / 库或 OS 临时目录 / 带日期记录 / 显式 `git add -f` 授权 / 仓外路径（FR-015、A-07、A-08）。
- **双落地与分发**：框架源（templates / shared owner page / `.specify/.gitignore` template）经既有镜像、init 与 instructions 刷新到达下游与 live 副本（FR-019、FR-020）。

门读数：`validate-requirements` status ok（0 error / 0 warning；357 行 / 33 definition rows / 2 shared strings，doc-order pass）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 10 预期 missing-path advisory）。

Clarify 阶段（2026-12-14，Mode A 无人值守自裁，无提问）：

- **宪法原则形态与双落地**：新增独立原则（不改 XVII）；live 编 `XXVI.`、template 编 `XXV.`；双语标题 `Gitignore Discipline (忽略纪律)`（半角括号）；只承载原则 + owner 页指针与零新机制句；同趟更新 `TEMPLATE_COUNT` 24→25、`LIVE_COUNT` 25→26、`COMMAND_COUNT` 17→18、watchlist 11→12、live 版本 1.22.0→1.23.0（MINOR）与 fast-fail 钉值（FR-002、FR-020）。
- **owner 页与边界**：新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md` 经 `sync-mirrors.py` 生成）为唯一定义点；既有 owner 页既有正文零改写，唯一强制指针加法在 `shared/workflow/artifact-commit-step.md` 暂存步前一行（FR-010、FR-011）。
- **门控接口**：只读确定性脚本 `scripts/python/gitignore-gate.py`（镜像同步生成）——`check-ignore`（`git check-ignore --no-index --stdin -z` → `ignored` / `not-ignored` / `non-git`）与 `classify`（候选路径集 × 意图交付物集 × 授权记录 → `intended` / `ignored-authorized` / `ignored` / `unignored-undeclared`，退出 0/1/2）；所有流程驱动提交经 `artifact-commit-step.md` 单行指针在暂存前调用（FR-008、FR-014）。
- **例外与授权记录**：五项例外封闭不变；`git add -f` 授权记录落在当前运行既有记录面（本 spec 子树 `test-evidence/`、`notes/` 证据落点类文件或运行 session / closeout 记录，不新建存储），封闭四字段 `path` / `reason` / `authority` / `recorded_at`，门控经 `--authorization-file` 程序校验，缺记录/不全/自我授权按无授权拒绝（FR-015）。
- **守卫落点与最小集**：`tests/contract/test_gitignore_discipline.py`（经 `run-tests.sh` 运行）；最小集 = FR-013 (a)–(e) + FR-015/016/017 例外/边界 fixture + 结构断言（FR-013）。
- **A-10 复扫**：保留绑定 125、不改绑（候选 046/083/091/111/124 与近期 115–124 行均不以本线为范围）。

Clarify 门读数：`validate-requirements` status ok（368 行 / 33 definition rows / 2 shared strings，doc-order pass）；`pre-analyze-check --stage requirements` decision=pass（0 error / 24 预期 missing-path advisory）；`overlap-check` decision=clear；追加后 Clarifications Q 行 5 → 11（append-only）；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`）。

Plan 阶段（2026-12-14，无人值守）：

- **设计产物**：`plan.md`（模板原位填充；25 行 Constitution Check 动态派生；T-001…T-003 决策张力；EP-001…EP-006 全部 verified；继承阻断 2 行 + 哨兵行）、`research.md`（Q1–Q8、M-01…M-11、C-D1…C-D6）、`data-model.md`（E-1…E-11 / I-01…I-10 / V-01…V-12）、`quickstart.md`（S-1…S-4）、`contracts/`（5 份 24 条款 C-01…C-24）、`feature-ref.md`（交付根 / 镜像映射 / FR→条款 23 行 / SC→证据 10 行）。
- **关键设计裁决**：规则正文唯一 owner 页 `shared/guidelines/gitignore-discipline.md`（镜像经 `sync-mirrors.py` 生成）；只读门控脚本 `scripts/python/gitignore-gate.py` 两动作——`check-ignore`（三值 `ignored` / `not-ignored` / `non-git`）与 `classify`（四值 `intended` / `ignored-authorized` / `ignored` / `unignored-undeclared`，退出 0/1/2；授权记录封闭四字段，`authority` 仅接受 `user:` 或 `record:<path>#<ruling>`）；`artifact-commit-step.md` 暂存步前一行指针；守卫 `tests/contract/test_gitignore_discipline.py`（FR-013(a)–(e) + FR-015/016/017 例外与边界 + 结构断言）。
- **同趟钉值（Fact Impact Sweep affected：4 test files / 6 fact entries）**：`test_constitution_double_landing.py`（TEMPLATE 24→25 / LIVE 25→26 / COMMAND 17→18 / watchlist 11→12）、`test_fast_fail_discipline.py`（版本 1.22.0→1.23.0、watchlist 11→12、原则行 25/24→26/25、节计数 42/43→43/44）、`test_pinning_distribution.py`（节计数 42/43→43/44）、`test_script_interface_contract.py`（`test_c26` 陈旧 MUST-include 计数 14→18）。
- **门读数**：`pre-analyze-check --stage plan` decision=pass（0 error / 80 预期 missing-path advisory）；`validate-decision-tensions` status ok（3 records，0 error / 0 warning）；`validate-requirements` status ok（0/0，368 行 / 33 definition rows / 2 shared strings）；`overlap-check` 记录为 overlap（49 条均为既有文件同路径/目录嵌套的历史演化声明，无新文件冲突，原样留档）；E3 `not-run-docs-only`（`test-evidence/plan.jsonl`）。
- **偏差披露**：plan 阶段对 `requirements.md` 的 FR-005 做了一处记号级澄清（避免外部测试条款记号被契约条款解析器误判为未定义条款）；不改 FR/SC 语义，已复跑 requirements 两级门。`test_script_interface_contract.py::test_c26` 的 14 计数在 HEAD 已陈旧（实测 17），本趟按新事实重钉为 18。

Tasks 阶段（2026-12-14，无人值守）：

- **任务清单**：`tasks.md` 按 6 个用户故事 + Setup / Foundational / Polish 共 9 相位组织，30 条任务行；Tests Mode ON（宪法 Principle IV Test-First & Contract-Driven；本特性交付可执行门控脚本与契约/结构守卫，不属 template-only 豁免）；红先义务按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，红跑完成门 GATE-5。
- **关键交付面覆盖**：owner 页 + 镜像（T014/T022）、宪法双落地（live `XXVI.` / template `XXV.` + 计数钉值与 `manage-constitution` MUST-include，T006/T018）、instructions 新顶层章节（template + live，T008/T009）、只读门控脚本 `scripts/python/gitignore-gate.py` + 镜像（T011/T012/T022）、`artifact-commit-step.md` 一行指针（T010）、守卫模块 `tests/contract/test_gitignore_discipline.py`（FR-013(a)–(e) + FR-015/016/017 例外与边界 + 结构断言，T004/T005）、4 个既有测试文件重钉（T018–T021）、分发与自托管双侧一致（T022/T023/T027）。
- **绿点归属**：24 个契约条款各恰认领一次（24/24，同契约内按条款序递增）；`Plan-Derived Coverage` 覆盖 33 个 Expected Artifact Set 成员 + 4 个 Fact Impact Sweep affected 测试文件 + 证据落点类。
- **门读数**：`validate-tasks.py` PASS（0 error / 0 warning）；`decomposition-check.py --mode tasks` decision=proceed（fr=23 / task rows=30，ceiling 120/160）；`pre-analyze-check --stage tasks` decision=pass（0 error / 99 预期 missing-path advisory；clauses=24）；`account-clause-coverage.py` status ok（claimed clauses 24、FR 23/23、uncovered-beyond-baseline 0；`coverage-baseline.txt` 冻结 787 行 / 785 名）；E3 `not-run-docs-only`（`test-evidence/tasks.jsonl`）。

Review 阶段（2026-12-15，round 2 修复后复评）：

- **四段结论**：过程 pass（增量，无新增；F3 本线关闭）/ 制品 pass（43/43；F2 关闭，F4/F5 开放 P2）/ 实现 pass（F1 独立复验关闭；241 定向集 comm -13=0，FIXED 1/NEW 0；smoke 26 passed rc 0）/ 代码段 pass（blocking 0 / important 0 / suggestion 2 / praise 2；receipt changed 71 / judged 25 / skipped 46 / gap 0；gate allow）；ARC accept（final_path pass 3 / total 3；迁移前 claimed Implemented → agree，迁移后 Ready for Review → agree）。
- **迁移**：`Implemented → Ready for Review` executed（四条件合取：tasks 0 open；评审证据已产出；当前 code-review 无 blocking；final-path 无 blocked/deferred/fail）。
- **维持开放 P2**：F4（SC-009 partial 允许集）/ F5（FR-014 --no-index 措辞）/ F6（stage-prompts 写面枚举）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/125-gitignore-discipline/requirements.md` — 23 FR / 10 SC / 14 assumptions / 10 RS rows / 6 EPs; Flow Class `execution`; the delegation original preserved verbatim in `**Input**`.
2. Constitution rule: a principle that project `.gitignore` and its patterns are the authoritative carrier of project will for version-control exclusion; hard prohibition on creating/leaving/staging/committing unignored non-deliverable files outside the closed exceptions; two verification points; pointer to the single owner page (FR-002…FR-004).
3. Instructions complete flow: four stages (create-time classification, pre-write ignore check, pre-staging/pre-commit gate, cleanup & exceptions) with pointer wiring to artifact-commit-step, confirmation-gates, temp-directory-discipline, directory-governance, owner page and phase commands (FR-005…FR-009).
4. OSOT boundaries: one owner page for the rule body; existing owner pages retain their scopes; only pointer-additive cross-links and guard pin updates (FR-010…FR-012).
5. Deterministic guard direction: candidate-path three-state judgment (`git check-ignore` as the single oracle), red/green counterexamples, a deterministic staging check reachable by commit-producing flows, closed exception set, tracked/non-git degradation (FR-013…FR-017).
6. Distribution & self-hosting: framework-source templates/shared page ride existing mirrors, `specify init` and instructions refresh; double-landing contract and guard pins updated in the same change; zero new mechanisms (FR-018…FR-023).
7. Plan-stage delivery bundle: `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / 5 contracts (C-01…C-24) / `feature-ref.md`; owner page + gate script interface + guard minimal set + Fact Impact Sweep affected pins (4 test files) finalized.
8. Tasks-stage artifact landed: `.specify/specs/125-gitignore-discipline/tasks.md` — 30 task rows across 9 phases (Setup 3 / Foundational 2 / US1 2 / US2 3 / US3 3 / US4 2 / US5 2 / US6 6 / Polish 7), Tests Mode ON, 24/24 clause green-point claims, Plan-Derived Coverage for the 33 EAS members + 4 affected pinned tests + evidence sink class; frozen `coverage-baseline.txt` (787 lines / 785 names) and tasks-stage gates/accounting/E3 evidence.
9. Implementation landed (2026-12-14): rule-body owner page `shared/guidelines/gitignore-discipline.md` (+ `.specify/` mirror), read-only gate `scripts/python/gitignore-gate.py` (`check-ignore` / `classify`, + mirror), constitution principle live `XXVI.` / template `XXV.`, instructions four-stage section + live refresh, `artifact-commit-step.md` one-line pointer, guard module `tests/contract/test_gitignore_discipline.py` (red-first 26 failed → 26 passed), four re-pinned guard files + 18th MUST-include entry, mirrors synced (`sync-mirrors.py --check` rc 0, six touched pairs byte-identical), fresh `specify init` fixture received principle/section/owner page/`.specify/.gitignore`, targeted related suite 300 passed / 9 failed all in frozen baseline (`comm -13` empty), scanners zero new violations; SC rows, smoke record, review dimensions, scope readings and Completion Gate readings in `verification.md`.

## Planned Delivery

- **Expected artifact set**: `.specify/specs/125-gitignore-discipline/plan.md` § `### Expected Artifact Set` — form `standard`
- **Fact impact sweep**: `.specify/specs/125-gitignore-discipline/plan.md` § `## Fact Impact Sweep` — `affected: 6`

## Implementation Notes

- **规则正文单一定义点**：宪法与 instructions 只放摘要 + 指针；不复述 owner 页细则或既有 owner 的规则表（FR-010、FR-011）。
- **统一忽略语义**：以 `git check-ignore` 为唯一 oracle，不实现自定义 pattern 匹配器（A-06）。
- **不改既有流程与正文**：既有 owner 页只做指针加法；`confirmation-gates.md` 判据与 `scan-temp-usage.py` 规则不变（FR-011、FR-012、FR-021）。
- **两顶帽子**：规则落框架源（templates / shared / init 路径），镜像由 `sync-mirrors.py` 生成，不手改 `.specify/` 镜像（FR-019）。
- **例外封闭**：包含且仅含五项（不增不减），增补须修订 owner 页（FR-015、A-07）。
- **本阶段为文档型阶段**：不跑测试；后续阶段经唯一入口 `scripts/bash/run-tests.sh` 采集守卫证据。
- **plan 阶段补充**：门控脚本只读、确定性、无网络（`optional-read-only` 面仍实现 `-h/--help/--version` 与未知选项 exit 2）；`classify` 用 `git check-ignore --no-index --stdin -z` 判候选（C-09/C-11 同一查询语义，覆盖已跟踪/已暂存路径）、另用同一 `--no-index` 查询单独扫描 `tracked-ignored` finding；授权记录四字段封闭且 `authority` 需 `user:`/`record:` 可解析形态；`.specify/.gitignore` 与模板本线不改（无新运行期目录）。

## Future Evolution Suggestions

- 若后续出现更多 git 宿主或非 git 项目形态，可评估在 owner 页补充显式降级细则，而不改变默认硬约束。
- 若仓内出现高频「宽 pattern 误伤记录」案例，可评估在 owner 页扩展例外条件的判定示例。
- 若既有 `git-utils` 保存命令需要与门控衔接，可按指针加法补注，不在本线重写其正文。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/125-gitignore-discipline.md
- Requirements: .specify/specs/125-gitignore-discipline/requirements.md
- Plan: .specify/specs/125-gitignore-discipline/plan.md
- Tasks: .specify/specs/125-gitignore-discipline/tasks.md
- Coverage Baseline: .specify/specs/125-gitignore-discipline/coverage-baseline.txt
- Research: .specify/specs/125-gitignore-discipline/research.md
- Data Model: .specify/specs/125-gitignore-discipline/data-model.md
- Quickstart: .specify/specs/125-gitignore-discipline/quickstart.md
- Contracts: .specify/specs/125-gitignore-discipline/contracts/（input-and-verbatim / governance-landing / gate-interface / owner-page-rules / guard-and-wiring）
- Feature Reference: .specify/specs/125-gitignore-discipline/feature-ref.md
- Quality Checklist: .specify/specs/125-gitignore-discipline/checklists/requirements.md
- Evidence: .specify/specs/125-gitignore-discipline/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / measurements-2026-12-14.txt / verbatim-check.txt / requirements.jsonl / clarify-facts.txt / clarify-gates.txt / clarify.jsonl / research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl / tasks-gates.txt / coverage-accounting.txt / tasks.jsonl）
- Owner page (to create in implementation): `shared/guidelines/gitignore-discipline.md`
- Gate script (to create in implementation): `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）
- Guard (to create in implementation): `tests/contract/test_gitignore_discipline.py`

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-14 | requirements | Draft | 23 FR / 10 SC / 14 assumptions / 10 RS rows / 6 EPs；validator `status ok` 0 error / 0 warning（357 行 / 33 definition rows / 2 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 10 预期 advisory）；E3 `not-run-docs-only`（stage_base=aaccec31d）；Feature 125 行 + 本详情文件已注册；绑定待 clarify 复扫（A-10） |
| 2026-12-14 | clarify | Draft | Mode A 无人值守自裁（6 条 Clarifications 行追加，Q 5→11）：宪法原则形态/编号与双落地计数 / owner 页落点与边界 / 门控接口与 artifact-commit-step 衔接 / 例外精化与 `git add -f` 授权记录 / 守卫落点与红/绿最小集 / A-10 复扫保留绑定 125；回写 FR-002/005/008/010/011/013/014/015 + Edge Cases + A-02/03/04/05/07/08/09/10；validator `status ok`（368 行 / 33 definition rows / 2 shared strings，doc-order pass）；pre-analyze `--stage requirements` pass（0 error / 24 预期 advisory）；overlap `clear`；E3 `not-run-docs-only`（stage_base=5eb1aa31f，`test-evidence/clarify.jsonl`） |
| 2026-12-14 | plan | Planned | 设计产物 bundle（plan / research / data-model / quickstart / 5 contracts 24 条款 / feature-ref）；Constitution Check 25 行动态派生；Decision Tensions T-001…T-003；EP-001…EP-006 verified；Inherited Blockers 2 行 + 哨兵；Fact Impact Sweep affected 4 test files / 6 fact entries（double-landing、fast-fail、pinning-distribution、script-interface test_c26）；`pre-analyze --stage plan` pass（0 error / 80 预期 advisory）；`validate-decision-tensions` ok 0/0；`validate-requirements` ok 0/0；`overlap-check` 49 条既有文件历史演化声明原样留档；E3 `not-run-docs-only`（stage_base=388d6ff87，`test-evidence/plan.jsonl`） |
| 2026-12-14 | tasks | Planned | tasks.md（30 任务行 / 9 相位；Tests Mode ON；红先义务与 GATE-5；绿点 24/24；Plan-Derived Coverage 33 EAS + 4 affected pinned tests + 证据类）；coverage-baseline 冻结（787 行 / 785 名）；`validate-tasks` PASS 0/0；`decomposition-check --mode tasks` proceed（fr=23 / task rows=30）；`pre-analyze --stage tasks` pass（0 error / 99 预期 advisory，clauses=24）；`account-clause-coverage` status ok（claimed clauses 24、FR 23/23、uncovered-beyond-baseline 0）；E3 `not-run-docs-only`（stage_base=a2c4c4a7d，`test-evidence/tasks.jsonl`） |
| 2026-12-14 | implement | Implemented | 实现落地：owner 页 `shared/guidelines/gitignore-discipline.md` + 镜像；只读门控脚本 `scripts/python/gitignore-gate.py`（`check-ignore` / `classify`，退出 0/1/2）+ 镜像；宪法原则 live `XXVI.` / template `XXV.`；instructions 四阶段章节模板 + live 刷新；`artifact-commit-step.md` 单行指针；守卫 `tests/contract/test_gitignore_discipline.py` 红先 26 失败 → 26/26 绿；4 个受钉测试文件同趟重钉 + manage-constitution MUST-include 18 条；`sync-mirrors.py --check` rc 0（6 对 byte-identical）；fresh `specify init` fixture 收到原则/流程章节/owner 页/`.specify/.gitignore`；定向相关套件 300 passed / 9 failed（全部落在冻结基线，`comm -13` 空）；scanner 零新增违规；`verification.md` 逐 SC 行 + smoke 记录 + review dimensions + scope readings + Completion Gate 读数 |
| 2026-12-15 | review | Ready for Review | round 2 修复后复评：round 1 P0 F1 / P1 F2 / P1 F3 关闭复验（两模块 6 failed/35 passed 全 ∈ 基线；241 文件定向集 166 failed 全 ∈ 基线，comm -13=0，FIXED 1 / NEW 0；guard 变异 6/6 仍判红；C-19 / owner 页 §2(c) 对齐 FR-006；GATE-1 补 `tests/contract/test_channel_engineering.py`）；round 2 无新增发现，P2 F4–F6 维持开放；code-review round 2 blocking 0（gate allow；receipt changed 71 / judged 25 / skipped 46 / gap 0）；ARC accept final 3/3；迁移 Implemented → Ready for Review executed（四条件全真） |
