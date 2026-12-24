# Quickstart: 126-analyze-report-persistence

**Feature**: 126-analyze-report-persistence → Feature 126 Analyze Report Persistence（分析报告持久化）
**Date**: 2026-12-16 · 命令以仓库根（worktree）为相对基准。

四个场景：S-1 首轮 analyze 持久化推演（无命令）；S-2 两轮复检与 rerun delta（无命令）；
S-3 确定性检查器调用（按例声明前提，implement 后可用）；S-4 镜像/命令副本基线核对（本阶段已执行，输出为实测）。

## S-1 — 首轮 analyze 持久化推演（无命令）

对任一特性 spec 目录 `<spec-dir>`（如 `.specify/specs/126-analyze-report-persistence`）运行 analyze 时，
最终产物落在 `analyze-reports/` 下，且分析对象产物保持只读：

1. **只读分析**：检测 passes、severity、验证波与同作者委派按既有 `skills/internal/analyze-artifacts/SKILL.md`
   方法执行；validation wave 的只读证明（分析仓库 `git status --porcelain` 未变化）先通过。
2. **轮次号**：读取 `<spec-dir>/analyze-reports/` 下现存最大 `round-NN`；无历史轮次则首轮为 `round-01`，
   否则新轮 = 最大编号 + 1（既有轮目录不改）。
3. **落盘四件**：`<spec-dir>/analyze-reports/round-<NN>/` 写入 `report.md`、`findings.jsonl`、`digest.json`、`round.json`；
   报告主表与 ledger 的 ID 集合一致；每条 finding 的 `locations` ≥ 1 个 `path:line` locus；规则正文见 owner
   `shared/definitions/analyze-report-definitions.md`（FR-014）。
4. **零 finding 同样落盘**：四件文件俱在——`findings.jsonl` 0 行、`digest.json` `{"entries": {}}`、
   `round.json` `verdict: "zero-findings"` + `passes_run` + `sampling`；报告呈现显式检测/抽样证据。
5. **只读边界**：除 `<spec-dir>/analyze-reports/round-<NN>/` 四件文件与既有 Wrap-up 记账（Run Determination /
   Exec Quant / Feedback Record）外，不写任何路径（含分析对象产物）。

## S-2 — 两轮复检与 rerun delta 推演（无命令）

round 2（修复后复检）读取 round 1 已持久化 ledger，而非依赖会话记忆：

1. **沿用 ID**：round 1 中仍存在的 finding 在 round 2 沿用原 ID、`status: "carried"`（或 C/H-only 轮的
   `status: "residue"`），不得重新编号或作为 New 列出；上一轮每个 ID 必须在本轮 ledger 出现。
2. **C/H-only 残留**：若 round 2 声明 `mode: "c-h-only"`，上一轮每条 open MEDIUM/LOW 必须以 residue row
   出现在本轮 ledger（同 ID、`disposition` ∈ 封闭词表、非空 `reason`）；集合必须相等，否则不关闭门禁。
3. **新 finding**：本轮首次出现的问题取该类别前缀下未占用的新序号（`^[A-Z]-\d{2}$`）。
4. **fixed 证据**：声明 `disposition: "fixed"` 的 finding 必须在同轮 `digest.json` 有同 ID 条目并满足核对的
   `match` 判决；缺条目或 `stale`/`invalid` 不算 fixed、不计入 Resolved；上一轮已关闭的 `fixed` 行在本轮保留时，
   同轮 `digest.json` 携带权威轮条目，检查器按本轮条目对当前文件核对；携带条目与权威轮不一致且不构成
   re-anchor 判 `invalid`；锚定行被后续无关编辑改变时，本轮可提交新 valid+`match` 条目 re-anchor 成为新权威轮。
5. **已关闭行保留与无权威轮分支**：上一轮 `fixed`/`rejected` 行在本轮以 `status: "carried"`、disposition 不变保留
   （`rejected` 保留非空 `reason`）；保留 `fixed` 行在 `digest.json` 原样携带权威轮（首次 `fixed`+`match` 轮）
   条目；保留 `rejected` 行不要求 digest 条目；若上一轮 `fixed` 声明从未有 `fixed`+`match` 权威轮（缺 digest/
   `stale`/`invalid`），本轮计 Carried over，携带最近 `fixed` 声明条目并标 `unverified`（无条目则不要求），
   本轮可补交一条新的结构有效 digest 条目，核对为 `match` 时本轮成为首个权威轮（Resolved 恢复）。
6. **delta 派生**：New = 本轮首次出现 ID（新 ID 即使本轮 `fixed`+`match` 也只归 New）；Resolved = 上一轮已存在
   ID 中，本轮 `fixed` 且 digest `match` 的 ID，或存在权威轮并按 `status: "carried"` 保留（携带条目仍 `match`
   或 re-anchor `match`）的 ID（Resolved 跨轮持久）；Carried over = 两轮均出现、本轮无有效 `fixed` 证据且
   disposition 非 `rejected`；三桶互斥，保留的 `rejected` 行不入三桶。
7. **保留**：round 1 目录及其文件不被修改、删除或覆盖，仍按路径/轮次可检索。

## S-3 — 确定性检查器调用（按例声明前提，implement 后可用）

```bash
python3 scripts/python/analyze-report-check.py --spec-dir .specify/specs/<spec-dir> [--round <NN>] [--repo <repo-root>] [--json]
```

**按例声明**：该命令指向的检查器脚本由 implement 阶段创建（本阶段不存在），故本阶段不执行；
其可执行性前提如下（`/speckit.tasks` 与 `/speckit.implement` 应复测而非继承）：

- 前提 1：检查器路径 = `scripts/python/analyze-report-check.py`（`contracts/digest-and-checker.contract.md` C-19
  的单一具名路径），镜像 `.specify/scripts/python/analyze-report-check.py` 由 `sync-mirrors.py` 生成；
- 前提 2：CLI 选项封闭为 `--spec-dir`（必填）、`--round`（缺省最大 `round-NN`）、`--repo`（缺省最近含
  `.specify/` 祖先）、`--json`，外加 `-h/--help/--version`；
- 前提 3：退出码封闭 0 = 全部通过、1 = 校验失败、2 = 输入/参数错误；`--json` 输出含逐条 digest verdict
  `match`/`stale`/`missing-digest`/`invalid`；
- 钉住该例的契约：`contracts/digest-and-checker.contract.md` C-19/C-20 与 `contracts/guard-and-boundary.contract.md` C-28
  （守卫测试覆盖红/绿 fixture）。
- 落位后的期望：match 判通过（rc 0）；`stale`/`missing-digest` 判失败（rc 1）并报告；缺失输入 rc 2。

## S-4 — 镜像/命令副本基线核对（本阶段已执行，2026-12-16 实测）

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

实测输出（2026-12-16，编辑前基线；`test-evidence/research-measurements.txt` M-04）：

- `sync-mirrors.py --check` → rc 0：`templates/ == .specify/templates/ (23 files)`、
  `skills/external/ == .specify/skills/ (540 files)`、`skills/internal/ == .specify/skills/internal/ (163 files)`、
  `agents/ == .specify/agents/templates/ (20 files)`、`scripts/ == .specify/scripts/ (140 files)`、
  `shared/ == .specify/shared/ (140 files)` 全部 byte-identical；六条 projection 检查 ok；
- `regen-command-copies.py --check` → rc 0：`OK: all per-tool command copies match the source templates.`

判定口径（C-26/C-27/C-33）：实现阶段编辑框架源后运行既有生成器的 `--write` 并重跑 `--check`，
与上述**编辑前基线**做单向比较（当前 drift 集合 − 基线 drift 集合 = ∅，即本 spec 触及镜像对无新增漂移）；
不使用「全绿」作为绝对判据。`--spec-dir` 修正与 7 个 analyze 面清零的实测读数见
`research.md` M-02/M-03 与 `test-evidence/research-measurements.txt`。
