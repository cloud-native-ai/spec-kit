# Research: 126-analyze-report-persistence — Phase 0（现状实测与设计输入）

**Date**: 2026-12-16 · **Branch**: `126-analyze-report-persistence` · **Stage base**: `7582c9a0d` · **Feature base**: `3152eaa21`
所有命令以仓库根（本 worktree）为相对基准、可复算；读数均为 2026-12-16 本仓实测，原始读数落
`test-evidence/research-measurements.txt`（M-01…M-10、C-D1…C-D5）。本文件只提供设计输入，不是运行时规则正文
（完整规则正文的唯一 owner 是 `shared/definitions/analyze-report-definitions.md`，FR-014）。

## Q1 — analyze 面现状、只读措辞与陈旧 `--spec` 形态是什么？

- **M-01（实测）**：七个 analyze 面的行数与关键锚点——`skills/internal/analyze-artifacts/SKILL.md` 246 行（:21 只读句；
  :34/:55 “findings JSONL”措辞；:39 增量复检协议；:110 陈旧命令）、`references/validation-and-report.md` 123 行
  （:76 “No file writes.”；:83–86 ID 规则）、`references/detection-and-severity.md` 173 行（本线不改）、
  `templates/commands/analyze.md` 87 行（:50 只读 + 记账例外；:54 陈旧命令；:55 输出无产物写入 + 记账例外）、
  `skills/external/sdd-loop-driver/references/stage-prompts.md` 490 行（:92 analyze 产物 = 阶段日志报告正文）、
  `references/dispatch-recipes.md` 423 行（:42 增量复检载荷；:199 analyze 门 = 日志报告正文）、
  `docs/reference/commands/analyze.md` 86 行（:1–2 Readers/Reading scenario；:74 “Strictly read-only — does not modify any files”）。
- **M-02 + C-D1（实测更正）**：陈旧 `account-clause-coverage.py --spec <spec-dir>` 形态实测分布在 **7 个文件**：
  源技能、`.specify/` 镜像、命令模板，以及 **4 份** per-tool 副本（`.claude/commands/speckit.analyze.md`、
  `.github/prompts/speckit.analyze.prompt.md`、`.qoder/commands/speckit.analyze.md`、`.opencode/command/speckit.analyze.md`）。
  requirements.md Clarifications 行称 “6 个 analyze 面 / 3 份 per-tool 副本”，实测 `.github/prompts/speckit.analyze.prompt.md`
  同样携带旧形态（C-D2：其文件名按生成器约定为 `.prompt.md`）；FR-016 的通用枚举（“及其 per-tool 副本”）覆盖全部 4 份，
  本 plan 与守卫按实测 7 文件范围清零；requirements 的 dated 记录不改写。
- **约束推论**：持久化契约落唯一 owner 页，分析消费面只做最小指针加法；既有 owner 正文（检测 passes / severity / 验证波）
  不改写；只读句只做最小对齐（FR-014、FR-015）；`--spec <spec-dir>` 在 7 文件计数清零（FR-016）。

## Q2 — coverage 引擎的 CLI 事实源与既有守卫是什么？

- **M-03（实测）**：`python3 scripts/python/account-clause-coverage.py --spec .specify/specs/125-gitignore-discipline`
  → `rc=2`、stderr `error: unrecognized option: --spec`；同引擎 `--spec-dir ...` → `rc=0`，首行
  `spec-dir: .specify/specs/125-gitignore-discipline`。argparse 声明（脚本 :573/:584/:587）：可选位置参数 `target`、
  `--spec-dir <spec-dir>`，另有 `--corpus-root/--baseline/--json/--list-named/--freeze`。
- **既有守卫**：`tests/contract/test_clause_coverage.py:1061–1083`——`ANALYZE_SKILL`/`ANALYZE_CMD` 常量、`test_c5_...`
  对含 `account-clause-coverage.py` 的行断言 `"--spec" in line` 且 `"--freeze" not in line`，并要求编号步骤
  `^### \d+\..*(?:Coverage|覆盖)`；`:1100/:1114` 断言命令面 Delegation 与 numbered section 提及该脚本。
- **约束推论**：统一为 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（不传 `--freeze`）：
  `--spec-dir` 同时被引擎接受且满足 `--spec` 子串断言，既有测试一字不改即保持绿；CLI 事实源 = 引擎 argparse/`--help`。

## Q3 — 镜像、每工具副本与 `specify init` 的分发拓扑是什么？

- **M-04（实测）**：`sync-mirrors.py --check` → rc 0（templates 23 / skills/external 540 / skills/internal 163 /
  agents 20 / scripts 140 / shared 140，六条 projection ok）；`regen-command-copies.py --check` → rc 0。`MIRROR_PAIRS`
  （`scripts/python/sync-mirrors.py:93–99`）：`templates → .specify/templates`（排除 `commands`，lenient）、
  `skills/external → .specify/skills`、`skills/internal → .specify/skills/internal`、`agents → .specify/agents/templates`、
  `scripts → .specify/scripts`（**strict**：镜像侧多余文件即 FAIL）、`shared → .specify/shared`（lenient）。
- **初始化分发**：`src/specify_cli/__init__.py` `copy_local_templates`（:2441）经 `copy_tree_with_rewrite`（:2397）
  复制 scripts / templates / skills（:2727/:2734）/ shared（:2760–2773），并在 :2586 生成 per-tool 命令副本；
  `skills/internal/<name>/` 保持嵌套，`skills/external/<name>/` 扁平化。
- **约束推论**：改动落框架源；`.specify/skills/**`、`.specify/shared/**`、`.specify/scripts/python/analyze-report-check.py`
  由既有生成器产出（不手改）；per-tool 命令副本由 `regen-command-copies.py` 生成 4 份；`specify init` 既有复制路径覆盖
  新增 owner 页与检查器，无需新增分发机制（FR-018）。

## Q4 — owner 页落点与 `shared/definitions/*.md` 的既有扫描约束？

- **M-05（实测）**：`shared/definitions/*.md` 现 28 份；目标 `shared/definitions/analyze-report-definitions.md` 尚未存在；
  同类兄弟体例为 `*-definitions.md`（如 `pinning-definitions.md`、`contract-clause-definitions.md` 以 `> **Single source of truth**`
  开篇并声明拥有的面）。新页镜像 `.specify/shared/definitions/analyze-report-definitions.md` 由 `sync-mirrors.py` 投影。
- **跨文件扫描约束（读源码实测）**：`tests/contract/test_decision_batch_contract.py` 遍历 `shared/definitions/*.md`
  禁止其他页出现 `待决策项来源清单`/`批次呈现契约`/`批次记录契约` 标题；`tests/contract/test_git_closeout_contract.py`
  扫描 `shared/**/*.md` 禁止第二 Close-out owner 形态；`tests/contract/test_agent_dispatch_mechanism.py` 禁止
  `Agent Template → Agent Instance → Agent Execution` 三层标记出现在两 owner 之外；确认门扫描器
  （`scan-confirmation-gates.py`）扫描 `templates/commands`、`skills`、`shared`，基线读数 30 blocking / 0 violations。
- **C-D4（实测约束）**：新 owner 页写入 `shared/definitions/` 后会被上述跨文件扫描与确认门扫描器读取，正文 MUST 避开决策批节标题、Close-out owner 标题、三层分类标记并保持零新增 blocking 确认门措辞；
  同时 `<spec-dir>/analyze-reports/` 是 Feature spec 树下的首个新目录种类，按 `shared/guidelines/directory-governance.md` §2/§3 的 Feature artifacts 目录地图登记义务，
  同趟 MUST 在 `shared/definitions/framework-map.md` 的 Feature specs 行增补指针注记（+ 镜像），故该文件进入 Expected Artifact Set 与镜像义务。
- **约束推论**：owner 页新建为唯一 owner 正文（FR-014）；写正文时避开上述跨文件扫描标记、零新增 blocking 确认门措辞；
  指针面只按路径/锚点引用，不复述规则表；目录登记同趟落 framework-map。

## Q5 — 新确定性检查器的脚本体例与接口契约要求？

- **M-06（实测）**：`scripts/python/` 既有只读引擎体例（如 `account-clause-coverage.py --help`）给出 `usage:` +
  `options:` + `side-effects:` + `exit-codes:` 四标签；`shared/definitions/script-interface-definitions.md` §1.0 说明
  只读脚本属 `optional-read-only`（`-h/--help`/`--version` 推荐、缺失不违规），§2 规定 `--version` 输出
  `<script-name> <framework-version>` 且版本从 `pyproject.toml` 有界读取，§4 规定未知选项非零拒绝；
  `scripts` 镜像对为 strict，新脚本必须有同路径 `.specify/scripts/python/` 镜像。
- **约束推论**：`scripts/python/analyze-report-check.py` 设计为 stdlib-only、只读、无网络、无写触发选项；
  提供 `-h/--help`、`--version`、未知选项 exit 2；CLI 封闭为 `--spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`；
  退出码 0 全通过 / 1 校验失败 / 2 输入或参数错误；结构化 `--json` 输出含逐条 digest verdict
  `match`/`stale`/`missing-digest`/`invalid`（FR-021、C-19/C-20）。

## Q6 — 触碰面的既有测试钉值有哪些，是否需要重钉？

- **M-07（实测，全部 coincidental）**：
  - `test_clause_coverage.py:1072–1083`：`--spec-dir` 保持 `--spec` 子串与 `--freeze` 禁止断言为绿。
  - `test_expression_compatibility.py:754–760`：两个改动文件的允许条目以 marker 形式存在
    （`skills/internal/analyze-artifacts/SKILL.md`：`strictly read-only on artifacts` / `wrap-up engine entries`；
    `templates/commands/analyze.md`：`read-only **on artifacts**` / `Wrap-up bookkeeping entries`）——改动必须保留这些字面量。
  - `test_sdd_loop_driver_wrapup_accounting.py:99–106`：`templates/commands/analyze.md` 不得含 `no file writes`，
    必须保留 `no artifact writes` / `sanctioned bookkeeping exception` / `read-only **on artifacts**`，并校验 PROVIDER 镜像一致。
  - `test_validation_carrier_contract.py:79–91`、`test_objective_analysis_gate.py:372–413`：`validation-and-report.md`
    的验证波/报告/节文字钉值必须原样保留。
  - `test_confirmation_gates_sweep.py:76`：`skills/internal/analyze-artifacts/SKILL.md` KEEP_LIST 句必须保留。
  - `test_decision_governance_contracts.py:590–616`：该技能需保留 `decision-definitions.md` 与 B-04/B-05/B-07 引用。
  - `test_registry_completeness.py:50–53`：`Total Features` 计数 == 行数（121，本线不增减行）。
  - `test_mirror_parity_suite.py` 动态派生镜像对，新文件落镜像后自动覆盖；`test_clause_coverage.py` 等不改写。
  - `test_expression_compatibility.py` 引用的 `.specify/specs/069a-.../notes/pre-change-file-hashes.txt` 在本树不存在
    （已归档至 `.specify/archive/specs/069a-.../`；C-D3 既有基线条件，与本线无关，本线不触碰）。
- **约束推论**：Fact Impact Sweep 结论 `affected: 0`（详见 `plan.md` § Fact Impact Sweep）；守卫修改只能通过**新增**文件；
  所有实现改动若需触碰既有测试钉值则不得削弱断言。

## Q7 — 既有 finding ID / 报告约定是什么？

- **M-08（实测）**：`.specify/specs/*/test-evidence/analyze*report*.md` 65 份报告共 1023 条匹配
  `^\| [A-Z]-[0-9]+ ` 的表格行；其中 3 条为非 finding 的 SHA-256 汇总行（列首以 `C-` 开头但非 finding ID），其余 1020/1020 全部匹配
  `^[A-Z]-\d{2}$`（类别首字母 + 两位零填充，如 `I-01`、`U-06`）。与 clarify-facts F6 的既有读数一致。
- **约束推论**：稳定 ID 形态 `^[A-Z]-\d{2}$`（FR-006）；跨轮沿用、不复用、不重编号；disposition 封闭词表
  `open`/`fixed`/`deferred`/`rejected`；residue 集合 = 上一轮 open MEDIUM/LOW（FR-008）；delta 派生与 `round.json`
  必填字段见 `data-model.md` / `contracts/ledger-records.contract.md`。

## Q8 — 阶段门与依赖集（Inherited Blockers）读数？

- **M-09（实测）**：依赖候选 `002/063/105/114/119/124` 的声明文件：002 详情仅（无 verification）；063/105/114/119/124
  有 `verification.md`（105 无独立详情文件，其 `features.md` 行 Details 指向 024 详情）；五份详情均无 `## Deferred` 节；
  verification 抽取仅命中 `124:SC-008_status=partial` 一行（其余无 blocked/deferred/partial 或非空 `deferred_tasks=`）。
  `plan.md` § Inherited Blockers 为该行给出 `not-applicable` 处置并记零行读数。
- **基线门（实测）**：flow-class lookup → `execution / - / source=declaration`；`validate-requirements.py` → ok
  0 error / 0 warning（401 行 / 33 definition rows / 0 shared strings）；`pre-analyze-check --stage requirements` →
  pass 0 error / 10 advisories（全部为 owner 页/镜像/检查器镜像尚不存在的预期 missing-path）；git 工作树 clean。
- **约束推论**：Execution Premises 表在 `plan.md` 拥有权威 Status/Decision 读数（EP-001…EP-006 由 requirements 的
  待验证项实测更新）；本阶段记录 E3 `not-run-docs-only`。

## Q9 — 设计裁决输入（摘要）

- **载体与轮次**：`<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`；两位零填充轮次号，
  首轮 `01`，新轮 = 现存最大编号 + 1；既有轮不覆盖/不修改/不删除，无自动清理上限；零 finding 四件俱在（FR-002/003/005/010，A-03）。
- **Digest 与检查器**：`digest.json` `entries` 按 ID 键入 `{locus, after_text, sha256}`；`fixed` 缺条目 → `missing-digest`；
  文件缺失/行漂移/文本不同/sha256 矛盾 → `stale`；仅四条件全真 → `match`；判决只由程序退出码/结构化输出给出
  （FR-012/FR-013/FR-021，A-06/A-09）。
- **写盘时序**：验证波的 `git status --porcelain` 只读证明先于持久化落盘；证明不排除声明路径（FR-004，A-07）。
- **范围边界**：segmented-run 每阶段边界全量基线回归不采纳，归 `efficiency-model.md` §2.1 两槽位预算 owner（FR-022）。
- **相关点修正**：7 文件陈旧 `--spec` 形态清零为 `--spec-dir <spec-dir>`；既有 `--spec` 子串断言保留不改写（FR-016）。
