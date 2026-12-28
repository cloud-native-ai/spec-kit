# Feature Detail: Analyze Report Persistence（分析报告持久化）

**Feature ID**: 126
**Name**: Analyze Report Persistence（分析报告持久化）
**Description**: 把 analyze 的报告与发现记录变成 spec 目录下的一等持久化制品：人类可读报告 + 机器可读 JSONL findings ledger + 按 stable finding ID 键入的 locus/after-text digest；stable finding IDs 与 dispositions 跨轮次一致（round 2 沿用上一轮 ID、不重复列旧 ID、C/H-only 轮残留行）；持久化契约拥有唯一 owner 文档，其余分析面按指针引用；修正 analyze 面 coverage 命令 `--spec` 与引擎接口不一致（exit 2）；driver 的 analyze 产物核验改为指向持久化产物；改动落框架源并经既有镜像/命令副本/init 分发给下游；以确定性守卫覆盖红/绿用例；segmented-run 每阶段边界全量基线回归明确不采纳（归既有两槽位测试预算 owner）。
**Status**: Ready for Review
**Created**: 2026-12-16
**Last Updated**: 2026-12-16（plan 落盘：plan 设计产物 bundle 落盘（plan/research/data-model/quickstart/feature-ref + 5 contracts 33 条款 C-01…C-33；14 E / 18 I / 16 V / 4 S）；Fact Impact Sweep affected 0（9 事实类：4 零命中、5 coincidental）；Constitution Check 26/26 Pass（v1.23.0；同作者审计 two scopes，findings 全部回写）；pre-analyze --stage plan pass 0 error / 60 预期 advisory（33 clauses / 23 FR / 10 SC / 12 files）；validate-requirements ok 0/0（401 行 / 33 definition rows / 0 shared strings）；validate-decision-tensions ok（4 records T-001…T-004）；overlap 84 条历史共享路径演化声明留档；E3 not-run-docs-only（stage_base=7582c9a0d）；状态 Draft → Planned；表头与数据行同趟编辑；tasks 落盘：tasks.md（32 任务行 / 10 相位；后由 T033 closure-repair 补至 33 行；Tests Mode ON；绿点 33/33）、coverage-baseline 冻结（787 行 / 785 名）、门读数与 E3 not-run-docs-only）；requirements 落盘：23 FR / 10 SC / 15 assumptions / 8 RS rows / 6 EPs；validator ok 0 error / 0 warning；flow-class lookup execution / - / source=declaration；pre-analyze requirements pass 0 error / 预期 missing-path advisory；E3 not-run-docs-only；Feature 126 行 + 本详情文件已注册；clarify 落盘：6 项裁决回写 FR-002…FR-017/021、Key Entities、Assumptions A-02…A-10 与 Clarifications Q 8→14 append-only；validator ok 0/0（401 行 / 33 definition rows / 0 shared strings）；pre-analyze pass 0 error / 10 预期 advisory；overlap clear；E3 not-run-docs-only（stage_base=94164f607）；绑定复扫保留 126）；2026-12-23（implement 落盘：T001–T032 全部 32 行 [x]；单一定义点 owner 页 `shared/definitions/analyze-report-definitions.md`（12 章 / 12 双语标题 / 7 双语术语，+镜像 byte-identical）；只读确定性检查器 `scripts/python/analyze-report-check.py`（+镜像；`--spec-dir/--round/--repo/--json`，退出码 0/1/2，digest verdict match/stale/missing-digest/invalid）；守卫 `tests/contract/test_analyze_report_persistence.py` 红先 37 失败 → 40 passed；7 个 analyze 面陈旧 `--spec` 形态清零为 `--spec-dir`；driver analyze 产物核验/门指向最新 `round-NN/` 持久化 report/ledger；`docs/reference/commands/analyze.md` 只读表述对齐 owner 指针；`sync-mirrors.py --check` / `regen-command-copies.py --check` rc 0；fresh `specify init` fixture 收到 owner 页/检查器/技能/模板；quickstart S-1…S-4 实测（`notes/quickstart-run.md`；S-3 match/stale/missing-digest/invalid rc 0/1/1/1、S-4 rc 0）；逐字复核 PASS（`test-evidence/verbatim-check-final.txt`）；范围闭合 violation 0（EAS 35 字面钉 + 126 spec 族 + Wrap-up 记录族 + observer 实例）；T024 segmented-run 每阶段边界全量基线回归明确不采纳（`test-evidence/boundary-check.txt`）；`verification.md` SC-001…SC-010 状态行 + RS-006/007/008 joint_acceptance + 三键 smoke 记录；GATE-1…GATE-5 PASS；候选树 C closure-acceptance-check verdict=accept（claimed_status=Planned）；两载体同趟保持 Planned，close-out B 翻 Planned → Implemented）；2026-12-23 close-out B（候选树 C=`922f50a73` 上 closure-acceptance-check verdict=accept，final_path 3/3 pass，tasks 32/32 `[x]`，reasons=[]，waived=[]；payload `test-evidence/closure-verdict.json` + 身份 `test-evidence/stage-evidence-index.md`；两载体同趟 `Planned → Implemented`；B^==C；`HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c` / `HARD_GATE_END_SHA` 收尾前值=C，U4 重写为 B）；2026-12-23（review 四段 + ARC：过程 pass〔P0 0 · P1 1 F1 · P2 4 F2–F5〕/ 制品 pass〔12/12；P0 0 · P1 0 · P2 2 F6/F7〕/ 实现 pass〔0 findings；guard 40 passed rc 0；10 模块 1266 passed / 11 failed 全 ∈ baseline comm -13=0；scope/regression pass〕/ 代码段 pass〔blocking 0 / important 0 / suggestion 1 / praise 2；gate allow；triage=run 73 文件〕；ARC accept / agree（final_path 3/3）；状态 Implemented → Ready for Review；评审记录 `test-evidence/review-report.md`）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 126（Analyze Report Persistence（分析报告持久化））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。
**Reading scenario**: 当需要核对 Feature 126 的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `126-analyze-report-persistence` (2026-12-16, per the dispatch brief's fixed identity). Motivation: analyze reports only live inside large stage logs and chat transcripts; `skills/internal/analyze-artifacts/SKILL.md` references a “findings JSONL” that has no on-disk carrier; `references/validation-and-report.md` states “No file writes”; `skills/external/sdd-loop-driver/references/stage-prompts.md` defines the analyze stage artifact as report body output in the stage log; and analyze → fix → re-check round trips lack per-finding locus (`file:line`) + after-text digests (7+ feedback entries).

The feature establishes a first-class persisted carrier under the analyzed feature's spec directory (human-readable report + machine-readable JSONL findings ledger + per-ID locus/after-text digest), stable finding IDs and dispositions consistent across rounds (reuse prior IDs, no renumber/residue prose-only gate input, C/H-only residue rows, deterministic rerun delta), a single owner document for the persistence contract with pointer-only references from consumer surfaces, the fix for the reproduced coverage-command mismatch (`--spec` → exit 2; engine accepts `--spec-dir`/positional), driver wiring to the persisted artifact, framework-source distribution through existing mirrors/command-copy/init paths, deterministic red/green guards, and an explicit boundary: segmented-run per-stage-boundary full baseline regression is not adopted (owned by the two-slot test budget).

## Latest Review

Requirements 阶段（2026-12-16，无人值守自裁决）：

- **委托原文与切片逐字承载**：`**Input**` 逐字保留派发简报 §1 授权原文（两段）；`## 特性切片（逐字自派发简报 §2）` 逐字保留 §2 原文与两条 backlog 引文（FR-001）。
- **一等持久化载体**：`<spec-dir>` 下确定性路径的报告 + 真实 JSONL ledger（“findings JSONL” 措辞必须解析到真实文件）；零 finding 也落盘显式结论；analyze 对分析对象产物保持只读，获准写面仅限声明文件与 Wrap-up 记账（FR-002…FR-005、A-03、A-04）。
- **stable IDs / dispositions / 跨轮次**：既有类别首字母前缀 ID、唯一且不复用；disposition 封闭词表默认 `open`/`fixed`/`deferred`/`rejected`（理由必填规则）；C/H-only residue row 规则进入持久化 ledger；rerun delta 可由前后 ledger 确定性派生；逐轮记录保留（FR-006…FR-010、A-05）。
- **finding→locus+after-text digest**：`path:line` locus 与按同一 stable ID 键入的 digest；确定性检查器判 match / stale / 缺 digest 不算 fixed（FR-011…FR-013、FR-021、A-06）。
- **OSOT owner**：持久化契约默认落 `shared/definitions/analyze-report-definitions.md`（镜像经 `sync-mirrors.py` 生成）；消费面按指针引用；既有 owner 边界保留（FR-014、FR-015、A-02）。
- **相关点裁定**：`--spec` 接口不一致纳入修复（默认 `--spec-dir <spec-dir>`，兼顾引擎接受与既有 `--spec` 子串断言，FR-016）；segmented-run 每阶段边界全量基线回归明确不采纳，归 `efficiency-model.md` §2.1 两槽位预算 owner（FR-022、A-13）。
- **分发与 driver 接线**：改动落框架源，经 `sync-mirrors.py` / `regen-command-copies.py` / `specify init` 分发；driver 的 analyze 产物核验指向持久化报告/ledger（FR-017…FR-019）。

门读数：`validate-requirements` status ok（0 error / 0 warning；390 行 / 33 definition rows / 0 shared strings，doc-order pass）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 预期 missing-path advisory）。

Clarify 阶段（2026-12-16，无人值守自裁决，Mode A：只写回 requirements.md 及其 checklist 与 test-evidence；6 项裁决追加为 `## Clarifications` Session clarify，Q 8→14 append-only）：

- **载体路径与轮次规则定稿**：`<spec-dir>/analyze-reports/round-<NN>/` 四件固定拼写文件（`report.md`、`findings.jsonl`、`digest.json`、`round.json`），轮次号两位零填充从 `01` 起、新轮 = 最大编号 + 1、既有轮不覆盖/不删除；零 finding 四文件俱在（ledger 0 行、digest 空 entries、round record `verdict: "zero-findings"`）。
- **Owner 与检查器定稿**：owner = `shared/definitions/analyze-report-definitions.md`（镜像经 `sync-mirrors.py`，定义点计数 = 1）；检查器 = `scripts/python/analyze-report-check.py`，CLI `--spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`，退出码 0/1/2。
- **ID / disposition / 跨轮字段定稿**：ID `^[A-Z]-\d{2}$`；disposition 封闭词表 `open`/`fixed`/`deferred`/`rejected`（`deferred`/`rejected` 与 residue row 必填 `reason`）；residue 集合 = 上一轮 open MEDIUM/LOW；`round.json` 字段（`schema_version`/`round`/`recorded_at`/`mode`/`verdict`/`scope`/`passes_run`/`sampling`/`touched_loci`/`reused_domains`/`carried`）；增量复检方法仍归 analyze-artifacts SKILL.md。
- **Digest 形态与核对定稿**：`digest.json` 的 `entries` 按 ID 键入，含 `locus`/`after_text`/`sha256`；`fixed` 缺 digest 判 `missing-digest`，文件缺失/行漂移/文本不同/sha256 矛盾判 `stale`，皆不计 fixed。
- **`--spec` 接口修复定稿**：统一 `account-clause-coverage.py --spec-dir <spec-dir>`（不传 `--freeze`），保留既有 `test_clause_coverage.py` 的 `--spec` 子串断言不改写；6 个 analyze 面陈旧形态清零；CLI 事实源 = 引擎 argparse/`--help`。
- **绑定复扫**：保留绑定 126、不改绑（候选 002/063/105/114/119/124 复核不绑定）。

门读数（clarify U4）：`validate-requirements` status ok（0 error / 0 warning；401 行 / 33 definition rows / 0 shared strings，doc-order pass）；`pre-analyze-check --stage requirements` decision=pass（0 error / 10 预期 missing-path advisory：owner 文档与校验器镜像尚待 plan/implement 创建）；`overlap-check` decision=clear（checked=1，overlaps=0，无 declaration artifact）；E3 `not-run-docs-only`（stage_base=94164f607）。

Review 阶段（2026-12-23，四段 + ARC，fresh-context 单执行体）：

- **四段结论**：过程 pass（P0 0 · P1 1 F1 · P2 4 F2–F5）/ 制品 pass（12/12，missing none；P0 0 · P1 0 · P2 2 F6/F7）/ 实现 pass（0 findings；base `b81ae6e24` → head `975801f8c`；smoke `bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_analyze_report_persistence.py` exit 0；guard 重跑 40 passed；10 模块 1266 passed / 11 failed 全 ∈ 282-name 基线 comm -13=0）/ 代码段 pass（blocking 0 / important 0 / suggestion 1 / praise 2；gate allow；triage=run 73 文件）。
- **ARC**：closure-acceptance-check `verdict=accept`；`final_path` pass 3 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 3；claimed `Implemented` → `agree`；无 `F-ACCEPTANCE`；迁移后复核 claimed `Ready for Review` → `agree`。
- **迁移**：`Implemented → Ready for Review` executed（四条件合取：0 deferred、review evidence 已产出、代码段无 blocking、final-path 无 blocked/deferred/fail）；两载体同趟更新（表头与行同趟；Total Features 保持 121）。
- **记录**：`test-evidence/review-report.md`（四段 + ARC + findings F1–F7 + 迁移）；`test-evidence/review-targeted-run.txt`（定向重跑 + 探测器读数）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/126-analyze-report-persistence/requirements.md` — 23 FR / 10 SC / 15 assumptions / 8 RS rows / 6 EPs; Flow Class `execution`; brief §1 and §2 verbatim blocks.
2. First-class persistence carrier: report + real JSONL findings ledger under `<spec-dir>` (deterministic path convention), zero-finding verdict persisted, read-only boundary reconciled with sanctioned write surface (FR-002…FR-005).
3. Finding lifecycle: stable IDs, minimal row fields, disposition closed set, residue rows, cross-round ID reuse and deterministic rerun delta, per-round record retention (FR-006…FR-010).
4. Finding digest: `path:line` locus + per-ID after-text digest + deterministic match/stale checker; missing digest is not closure evidence (FR-011…FR-013, FR-021).
5. OSOT: single owner document for the persistence contract; consumer surfaces carry pointers; existing owner boundaries preserved (FR-014, FR-015).
6. Related-point fixes: coverage command argument alignment (`--spec` exit 2 → engine-accepted form) and explicit boundary for segmented-run full baseline regression (FR-016, FR-022).
7. Distribution & wiring: framework source → mirrors/per-tool copies/`specify init`; driver analyze artifact verification points at persisted report/ledger; docs page read-only wording aligned (FR-017…FR-019).
8. Deterministic guard direction: red/green pytest contract tests via `scripts/bash/run-tests.sh` covering persistence fields, two-round ID/residue, digest match/stale, coverage invocation, owner single-point and mirror/distribution (FR-020).
9. Clarify adjudications (2026-12-16): carrier path convention `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}` with retention/numbering; owner page `shared/definitions/analyze-report-definitions.md` (+ mirror); deterministic checker `scripts/python/analyze-report-check.py` (`--spec-dir/--round/--repo/--json`, exit 0/1/2); ID `^[A-Z]-\d{2}$`, disposition closed set with required reasons, residue rows and `round.json` fields; digest `locus`/`after_text`/`sha256` match/stale rules; `--spec-dir` compatibility pinned against the existing `--spec` substring guard; feature binding re-scan keeps 126.
10. Tasks-stage artifact landed: `.specify/specs/126-analyze-report-persistence/tasks.md` — 33 task rows across 10 phases (T033 closure-repair added 2026-12-23) (Setup 2 / Foundational 2 / US1 3 / US2 4 / US3 3 / US4 4 / US5 2 / US6 3 / US7 1 / Polish 8), Tests Mode ON, 33/33 clause green-point claims, Plan-Derived Coverage for the 35 EAS members + evidence sink class (Fact Impact Sweep affected 0); frozen `coverage-baseline.txt` (787 lines / 785 names) and tasks-stage gates/accounting/E3 evidence.

11. Implement-stage delivery landed (2026-12-23): owner page `shared/definitions/analyze-report-definitions.md` (+ mirror), read-only checker `scripts/python/analyze-report-check.py` (+ mirror), guard module `tests/contract/test_analyze_report_persistence.py` (40 passed; red-first 37 failed → green), 7 analyze faces fixed to `--spec-dir <spec-dir>`, driver/docs wiring, generators `--check` rc 0 and fresh-init distribution verified, quickstart S-1…S-4 run, verbatim re-check PASS, scope closure violation 0, SC-001…SC-010 + smoke record + RS-006/007/008 joint acceptance, Completion Gate GATE-1…GATE-5 PASS, and candidate tree C closure-acceptance-check verdict `accept` (claimed_status `Planned`).

## Planned Delivery

- **Expected artifact set**: `.specify/specs/126-analyze-report-persistence/plan.md` § `### Expected Artifact Set` — form `standard`
- **Fact impact sweep**: `.specify/specs/126-analyze-report-persistence/plan.md` § `## Fact Impact Sweep` — `affected: 0`

## Implementation Notes

- **单一定义点**：持久化契约的规则正文只落 owner 文档；analyze 技能/模板/driver 文案/docs 页只按路径引用，不复述规则表（FR-014、FR-015）。
- **不新增运行期 store**：持久化文件在 per-feature spec 目录内，不改 `runtime-store-layout`，不新增常驻服务（FR-004、A-14）。
- **只读保证不削弱**：analyze 只读于分析对象产物；clarify 定稿持久化落盘发生在 validation wave 完成且 `git status --porcelain` 只读证明通过之后，证明不排除路径，不放宽只读本身（A-07）。
- **两顶帽子**：规则与脚本落框架源，镜像/副本由既有生成器产生，不手改（FR-018）。
- **覆盖命令守卫兼容**：clarify 定稿统一 `--spec-dir <spec-dir>`，同时满足引擎与既有 `test_clause_coverage.py` 的 `--spec` 子串断言（该断言不改写不削弱）（FR-016）。
- **测试预算**：requirements 与 clarify 为文档型阶段，E3 记 `not-run-docs-only`；后续阶段经唯一入口 `scripts/bash/run-tests.sh` 采集守卫证据。

- **plan 阶段补充**：唯一 owner 页 `shared/definitions/analyze-report-definitions.md`（+镜像）承载全部持久化契约；检查器 `scripts/python/analyze-report-check.py`（+镜像）为只读 stdlib 脚本（CLI `--spec-dir/--round/--repo/--json`，退出码 0/1/2，verdict `match`/`stale`/`missing-digest`/`invalid`）；`analyze-reports/` 目录种类按 directory-governance §3 同趟登记 `shared/definitions/framework-map.md` Feature specs 行（+镜像）；7 个 analyze 面陈旧 `--spec <spec-dir>` 形态清零为 `--spec-dir <spec-dir>`（含 `.github/prompts/speckit.analyze.prompt.md` 第 4 份 per-tool 副本，C-D1）；写盘时序在 validation wave 只读证明之后；segmented-run 每阶段边界全量基线回归不采纳（efficiency-model §2.1 owner）。

## Future Evolution Suggestions

- 若后续 analyze 需要跨 feature 汇总报告，可评估在 owner 文档中增补聚合指针，不改变 per-feature 载体约定。
- 若 ledger 消费面增多，可评估让更多确定性检查器复用同一校验入口，而非各自解析 JSONL。
- 若测试预算 owner 后续决定引入阶段边界全量回归，应按新事实在该 owner 下另行变更，而不在本特性内暗改。

2026-12-28 remediation note: per-tool analyze copies were reduced by Feature 138 to `.qoder/commands/speckit.analyze.md` only; the 4 per-tool copy count in earlier plan/requirements text is dated history. Current task count is 33/33 (T033 closure-repair). On 2026-12-28 the analyze-report-check locus parser was hardened to reject `..` segments and targets resolving outside `--repo` (tests updated).

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/126-analyze-report-persistence.md
- Requirements: .specify/specs/126-analyze-report-persistence/requirements.md
- Plan: .specify/specs/126-analyze-report-persistence/plan.md
- Plan bundle: research.md / data-model.md / contracts/ / quickstart.md / feature-ref.md
- Tasks: .specify/specs/126-analyze-report-persistence/tasks.md
- Quality Checklist: .specify/specs/126-analyze-report-persistence/checklists/requirements.md
- Evidence: .specify/specs/126-analyze-report-persistence/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / measurements-2026-12-16.txt / verbatim-check.txt / requirements.jsonl / clarify-facts.txt / clarify-gates.txt / clarify.jsonl / research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl / tasks-gates.txt / coverage-accounting.txt / tasks.jsonl）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-16 | requirements | Draft | 23 FR / 10 SC / 15 assumptions / 8 RS rows / 6 EPs；validator `status ok` 0 error / 0 warning（390 行 / 33 definition rows / 0 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 预期 advisory）；E3 `not-run-docs-only`（stage_base=3152eaa21）；Feature 126 行 + 本详情文件已注册；绑定待 clarify 复扫（A-10） |
| 2026-12-16 | clarify | Draft | Mode A 无人值守自裁决：6 项裁决追加 Clarifications（Q 8→14，append-only）并回写 FR-002/003/004/005/006/007/008/009/010/011/012/013/014/015/016/017/021、Key Entities 与 Assumptions A-02…A-10；A-10 复扫保留绑定 126；validator `status ok` 0 error / 0 warning（401 行 / 33 definition rows / 0 shared strings，doc-order pass）；pre-analyze `--stage requirements` pass（0 error / 10 预期 missing-path advisory）；overlap `clear`；E3 `not-run-docs-only`（stage_base=94164f607） |
| 2026-12-16 | plan | Planned | 设计产物 bundle（plan.md / research.md / data-model.md / contracts/ 5 文件 33 条款 / quickstart.md / feature-ref.md）；Constitution Check 26/26 Pass（v1.23.0）；Decision Tensions 4 records (T-001…T-004)；Fact Impact Sweep affected 0（9 事实类：4 零命中、5 coincidental）；同作者审计 two scopes（findings 已全部回写）；pre-analyze `--stage plan` pass（0 error / 60 预期 missing-path advisory；33 clauses / 23 FR / 10 SC / 12 files）；validate-requirements ok 0/0；validate-decision-tensions ok；overlap 84 条历史共享路径演化声明留档；E3 `not-run-docs-only`（stage_base=7582c9a0d）；状态 `Draft → Planned` |
| 2026-12-16 | tasks | Planned | tasks.md（32 任务行 / 10 相位；历史记录，现为 33 行（T033 closure-repair）；Tests Mode ON；红先义务与 GATE-5；绿点 33/33；Plan-Derived Coverage 35 EAS + 证据类）；coverage-baseline 冻结（787 行 / 785 名）；`validate-tasks` PASS 0/0；`decomposition-check --mode tasks` proceed（fr=23 / task rows=32）；`pre-analyze --stage tasks` pass（0 error / 86 预期 advisory，clauses=33）；`account-clause-coverage` status ok（claimed clauses 33、FR 23/23、uncovered-beyond-baseline 0）；E3 `not-run-docs-only`（stage_base=403894c53，`test-evidence/tasks.jsonl`） |
| 2026-12-23 | implement | Implemented | T001–T033 全量闭合（33/33 `[x]`，Tests Mode ON；T033 closure-repair 补齐）；owner 页 12 章 / 12 双语标题；只读检查器 + 镜像；守卫 `test_analyze_report_persistence.py` 40 passed（红先 37 failed → 绿）；7 analyze 面 `--spec-dir` 清零；driver 接线；`sync-mirrors.py --check` / `regen-command-copies.py --check` rc 0；fresh init fixture rc 0；quickstart S-1…S-4 实测（`notes/quickstart-run.md`）；verbatim PASS；scope-closure violation 0；SC-001…SC-010 + smoke + RS-006/007/008 `joint_acceptance`；GATE-1…GATE-5 PASS；候选树 C closure-acceptance-check verdict=accept（claimed_status=`Planned`）；状态保持 `Planned`（close-out B 同趟 `Planned → Implemented`） |
| 2026-12-23 | close-out | Implemented | close-out B：候选树 C=`922f50a73` closure-acceptance-check verdict=accept（final_path 3/3 pass，tasks 32 closed / 0 open，smoke 40 passed，reasons=[]，waived=[]）；payload `test-evidence/closure-verdict.json`（sha256 `84015ccf95…8e15`）+ 身份 `test-evidence/stage-evidence-index.md`（`CLOSURE_READING_COMMIT=922f50a73`，`CLOSURE_READING_AT=2026-12-23T12:21:23Z`）；两载体同趟 `Planned → Implemented`；B^==C；`HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c`，`HARD_GATE_END_SHA` 收尾前值=`922f50a73`（U4 重写为 B） |
| 2026-12-23 | review | Ready for Review | 四段 + ARC（fresh-context 单执行体，requested=24 / effective=1 / single-unit）：过程 pass（P0 0 · P1 1 F1 · P2 4 F2–F5）/ 制品 pass（12/12；P0 0 · P1 0 · P2 2 F6/F7）/ 实现 pass（0 findings；base `b81ae6e24` → head `975801f8c`；smoke exit 0；guard 40 passed rc 0；10 模块 1266 passed / 11 failed 全 ∈ 基线 comm -13=0）/ 代码段 pass（blocking 0 / important 0 / suggestion 1 / praise 2；gate allow；triage=run 73 文件）；ARC accept / agree（final_path pass 3 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 3；无 F-ACCEPTANCE）；`Implemented → Ready for Review` executed（四条件全真；两载体同趟；Total Features 121）；记录 `test-evidence/review-report.md` + `review-targeted-run.txt` |
